#!/usr/bin/env python3
"""
Explore Jira data from Tauck KSF project (initial onsite user testing).
Fetches all issues, analyzes schema, and exports data for analysis.
"""

import os
import sys
import json
import csv
from datetime import datetime
from typing import Dict, List, Any
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv
import pandas as pd

# Load environment variables
load_dotenv()

JIRA_BASE_URL = os.getenv('JIRA_BASE_URL', 'https://tauckdev.atlassian.net')
JIRA_USERNAME = os.getenv('JIRA_USERNAME')
JIRA_API_TOKEN = os.getenv('JIRA_API_TOKEN')
PROJECT_KEY = os.getenv('JIRA_PROJECT_KEY', 'KSF')

# Set up authentication
auth = HTTPBasicAuth(JIRA_USERNAME, JIRA_API_TOKEN)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def fetch_project_metadata() -> Dict[str, Any]:
    """Fetch project metadata and configuration."""
    url = f"{JIRA_BASE_URL}/rest/api/3/project/{PROJECT_KEY}"
    
    try:
        response = requests.get(url, auth=auth, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching project metadata: {e}", file=sys.stderr)
        return {}

def fetch_all_fields() -> List[Dict[str, Any]]:
    """Fetch all available Jira fields."""
    url = f"{JIRA_BASE_URL}/rest/api/3/field"
    
    try:
        response = requests.get(url, auth=auth, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching fields: {e}", file=sys.stderr)
        return []

def fetch_issues(jql: str, max_results: int = 100) -> List[Dict[str, Any]]:
    """Fetch issues using JQL with pagination."""
    # Try API v2 first
    url = f"{JIRA_BASE_URL}/rest/api/2/search"
    all_issues = []
    start_at = 0
    
    while True:
        params = {
            "jql": jql,
            "startAt": start_at,
            "maxResults": max_results
        }
        
        try:
            response = requests.get(url, auth=auth, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()
            
            issues = data.get('issues', [])
            all_issues.extend(issues)
            
            total = data.get('total', 0)
            print(f"Fetched {len(all_issues)} of {total} issues...")
            
            # Check if we've fetched all issues
            if start_at + max_results >= total:
                break
            
            start_at += max_results
            
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 410:
                print(f"\n⚠️  Search endpoint returned 410 (Gone). This might mean:")
                print(f"   - The project has no issues yet")
                print(f"   - The search endpoint has been deprecated for this project")
                print(f"   - The project might be archived")
                print(f"\n   Attempting alternate method...")
                # Try with agile/board API if available
                return fetch_issues_alternate()
            else:
                print(f"Error fetching issues: {e}", file=sys.stderr)
                break
        except requests.exceptions.RequestException as e:
            print(f"Error fetching issues: {e}", file=sys.stderr)
            break
    
    return all_issues

def fetch_issues_alternate() -> List[Dict[str, Any]]:
    """Try alternate method to fetch issues."""
    # Try to get issues from project directly
    try:
        url = f"{JIRA_BASE_URL}/rest/api/2/project/{PROJECT_KEY}/statuses"
        response = requests.get(url, auth=auth, headers=headers)
        response.raise_for_status()
        print("   ✅ Project statuses accessible")
    except:
        pass
    
    return []

def extract_text_from_adf(adf_content: Any) -> str:
    """Extract plain text from Atlassian Document Format (ADF)."""
    if not isinstance(adf_content, dict):
        return str(adf_content) if adf_content else ''
    
    text_parts = []
    
    def traverse(node):
        if isinstance(node, dict):
            if node.get('type') == 'text':
                text_parts.append(node.get('text', ''))
            if 'content' in node:
                for child in node['content']:
                    traverse(child)
        elif isinstance(node, list):
            for item in node:
                traverse(item)
    
    traverse(adf_content)
    return ' '.join(text_parts)

def analyze_issue_structure(issues: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Analyze the structure and patterns in issues."""
    analysis = {
        'total_issues': len(issues),
        'issue_types': {},
        'statuses': {},
        'priorities': {},
        'labels': {},
        'components': {},
        'custom_fields_used': set(),
        'created_dates': [],
        'resolved_dates': []
    }
    
    for issue in issues:
        fields = issue.get('fields', {})
        
        # Issue type
        issue_type = fields.get('issuetype', {}).get('name', 'Unknown')
        analysis['issue_types'][issue_type] = analysis['issue_types'].get(issue_type, 0) + 1
        
        # Status
        status = fields.get('status', {}).get('name', 'Unknown')
        analysis['statuses'][status] = analysis['statuses'].get(status, 0) + 1
        
        # Priority
        priority = fields.get('priority', {})
        if priority:
            priority_name = priority.get('name', 'None')
            analysis['priorities'][priority_name] = analysis['priorities'].get(priority_name, 0) + 1
        
        # Labels
        labels = fields.get('labels', [])
        for label in labels:
            analysis['labels'][label] = analysis['labels'].get(label, 0) + 1
        
        # Components
        components = fields.get('components', [])
        for component in components:
            comp_name = component.get('name', 'Unknown')
            analysis['components'][comp_name] = analysis['components'].get(comp_name, 0) + 1
        
        # Custom fields that are populated
        for field_key, field_value in fields.items():
            if field_key.startswith('customfield_') and field_value is not None:
                analysis['custom_fields_used'].add(field_key)
        
        # Dates
        if fields.get('created'):
            analysis['created_dates'].append(fields['created'])
        if fields.get('resolutiondate'):
            analysis['resolved_dates'].append(fields['resolutiondate'])
    
    # Convert set to list for JSON serialization
    analysis['custom_fields_used'] = list(analysis['custom_fields_used'])
    
    return analysis

def issues_to_csv(issues: List[Dict[str, Any]], filename: str):
    """Convert issues to CSV format."""
    if not issues:
        print("No issues to export to CSV")
        return
    
    rows = []
    for issue in issues:
        fields = issue.get('fields', {})
        
        # Extract description text
        description_raw = fields.get('description', '')
        description = extract_text_from_adf(description_raw)
        
        row = {
            'key': issue.get('key', ''),
            'summary': fields.get('summary', ''),
            'issue_type': fields.get('issuetype', {}).get('name', ''),
            'status': fields.get('status', {}).get('name', ''),
            'priority': fields.get('priority', {}).get('name', '') if fields.get('priority') else '',
            'created': fields.get('created', ''),
            'updated': fields.get('updated', ''),
            'resolved': fields.get('resolutiondate', ''),
            'reporter': fields.get('reporter', {}).get('displayName', '') if fields.get('reporter') else '',
            'assignee': fields.get('assignee', {}).get('displayName', '') if fields.get('assignee') else '',
            'labels': ', '.join(fields.get('labels', [])),
            'components': ', '.join([c.get('name', '') for c in fields.get('components', [])]),
            'description': description[:500] if description else '',  # Truncate long descriptions
        }
        rows.append(row)
    
    # Write to CSV
    df = pd.DataFrame(rows)
    df.to_csv(filename, index=False)
    print(f"\n✅ Exported {len(rows)} issues to {filename}")

def main():
    print("=" * 80)
    print("TAUCK KSF JIRA DATA EXPLORATION")
    print("=" * 80)
    print(f"\nProject: {PROJECT_KEY}")
    print(f"Jira Instance: {JIRA_BASE_URL}")
    print(f"Username: {JIRA_USERNAME}\n")
    
    # Fetch project metadata
    print("📋 Fetching project metadata...")
    project_meta = fetch_project_metadata()
    if project_meta:
        print(f"   Project Name: {project_meta.get('name', 'N/A')}")
        print(f"   Project Type: {project_meta.get('projectTypeKey', 'N/A')}")
        print(f"   Lead: {project_meta.get('lead', {}).get('displayName', 'N/A')}")
    
    # Fetch available fields
    print("\n🔍 Fetching available fields...")
    all_fields = fetch_all_fields()
    print(f"   Total fields available: {len(all_fields)}")
    
    # Fetch all issues
    print(f"\n📥 Fetching all issues from project {PROJECT_KEY}...")
    jql = f"project={PROJECT_KEY} ORDER BY created DESC"
    issues = fetch_issues(jql)
    print(f"\n✅ Fetched {len(issues)} total issues")
    
    if not issues:
        print("\n⚠️  No issues found in project.")
        print("   This could mean:")
        print("   - User testing hasn't started yet and no issues have been created")
        print("   - Issues exist but search API has access restrictions")
        print("   - The project is set up but not yet populated")
        print("\n   Continuing with project structure analysis...")
        issues = []  # Continue with empty list
    
    # Analyze issue structure
    print("\n📊 Analyzing issue structure...")
    analysis = analyze_issue_structure(issues)
    
    print(f"\n   Issue Types:")
    for issue_type, count in sorted(analysis['issue_types'].items(), key=lambda x: x[1], reverse=True):
        print(f"      {issue_type}: {count}")
    
    print(f"\n   Statuses:")
    for status, count in sorted(analysis['statuses'].items(), key=lambda x: x[1], reverse=True):
        print(f"      {status}: {count}")
    
    print(f"\n   Priorities:")
    for priority, count in sorted(analysis['priorities'].items(), key=lambda x: x[1], reverse=True):
        print(f"      {priority}: {count}")
    
    if analysis['labels']:
        print(f"\n   Top Labels:")
        for label, count in sorted(analysis['labels'].items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"      {label}: {count}")
    
    if analysis['components']:
        print(f"\n   Components:")
        for comp, count in sorted(analysis['components'].items(), key=lambda x: x[1], reverse=True):
            print(f"      {comp}: {count}")
    
    # Save raw data
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    print("\n💾 Saving data...")
    
    # Save raw issues
    raw_filename = 'ksf_issues_raw.json'
    with open(raw_filename, 'w') as f:
        json.dump({
            'fetched_at': timestamp,
            'total_issues': len(issues),
            'jql': jql,
            'issues': issues
        }, f, indent=2)
    print(f"   ✅ Saved raw data to {raw_filename}")
    
    # Save analysis
    analysis_filename = 'ksf_analysis.json'
    with open(analysis_filename, 'w') as f:
        json.dump(analysis, f, indent=2)
    print(f"   ✅ Saved analysis to {analysis_filename}")
    
    # Save project metadata
    meta_filename = 'ksf_project_metadata.json'
    with open(meta_filename, 'w') as f:
        json.dump({
            'project': project_meta,
            'fields': all_fields
        }, f, indent=2)
    print(f"   ✅ Saved metadata to {meta_filename}")
    
    # Export to CSV
    csv_filename = 'ksf_issues.csv'
    issues_to_csv(issues, csv_filename)
    
    # Sample issues for inspection
    if issues:
        print("\n📋 Sample Issues (first 3):")
        for i, issue in enumerate(issues[:3], 1):
            fields = issue.get('fields', {})
            print(f"\n   {i}. [{issue.get('key')}] {fields.get('summary', 'N/A')}")
            print(f"      Type: {fields.get('issuetype', {}).get('name', 'N/A')}")
            print(f"      Status: {fields.get('status', {}).get('name', 'N/A')}")
            print(f"      Priority: {fields.get('priority', {}).get('name', 'N/A') if fields.get('priority') else 'None'}")
    else:
        print("\n📋 No issues to display - project appears to be empty")
        print("   Project Structure Analysis:")
        print(f"   - Project Name: {project_meta.get('name', 'N/A')}")
        print(f"   - Project Key: {PROJECT_KEY}")
        print(f"   - Project Type: {project_meta.get('projectTypeKey', 'N/A')}")
        print(f"   - Total Fields Available: {len(all_fields)}")
        print(f"   - Project Lead: {project_meta.get('lead', {}).get('displayName', 'N/A')}")
    
    print("\n" + "=" * 80)
    print("✅ DATA EXPLORATION COMPLETE")
    print("=" * 80)
    print("\nNext steps:")
    if issues:
        print("1. Review ksf_issues.csv for a quick overview")
        print("2. Examine ksf_analysis.json for patterns")
        print("3. Inspect ksf_issues_raw.json for full details")
    else:
        print("1. Review ksf_project_metadata.json for project structure")
        print("2. Check if user testing has begun and issues should be created")
        print("3. Verify project permissions and access")
    print("4. Generate DATA_EXPLORATION_FINDINGS.md document")
    print("5. Create TAM/CSM analysis based on findings")
    print()

if __name__ == '__main__':
    main()

