#!/usr/bin/env python3
"""
Analyze KSF issues from exported JSON file.
Use this after exporting data via browser console or Jira export.
"""

import json
import sys
import csv
from datetime import datetime
from collections import Counter
import pandas as pd

def extract_text_from_adf(adf_content):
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

def analyze_issues(json_file):
    """Analyze issues from exported JSON."""
    
    print("=" * 80)
    print("KSF ISSUES ANALYSIS - From Exported Data")
    print("=" * 80)
    
    # Load data
    with open(json_file, 'r') as f:
        data = json.load(f)
    
    issues = data.get('issues', [])
    total = len(issues)
    
    print(f"\n✅ Loaded {total} issues from {json_file}")
    print(f"   Exported at: {data.get('exportedAt', 'Unknown')}")
    print(f"   JQL: {data.get('jql', 'Unknown')}")
    
    # Analysis
    issue_types = Counter()
    statuses = Counter()
    priorities = Counter()
    labels = Counter()
    components = Counter()
    assignees = Counter()
    reporters = Counter()
    
    created_dates = []
    resolved_dates = []
    
    rows = []
    
    for issue in issues:
        key = issue.get('key', '')
        fields = issue.get('fields', {})
        
        # Basic fields
        summary = fields.get('summary', '')
        issue_type = fields.get('issuetype', {}).get('name', 'Unknown')
        status = fields.get('status', {}).get('name', 'Unknown')
        priority = fields.get('priority', {})
        priority_name = priority.get('name', 'None') if priority else 'None'
        
        # People
        assignee = fields.get('assignee', {})
        assignee_name = assignee.get('displayName', 'Unassigned') if assignee else 'Unassigned'
        
        reporter = fields.get('reporter', {})
        reporter_name = reporter.get('displayName', 'Unknown') if reporter else 'Unknown'
        
        # Categorization
        issue_labels = fields.get('labels', [])
        issue_components = fields.get('components', [])
        
        # Dates
        created = fields.get('created', '')
        updated = fields.get('updated', '')
        resolved = fields.get('resolutiondate', '')
        
        # Description
        description_raw = fields.get('description', '')
        description = extract_text_from_adf(description_raw)
        
        # Count
        issue_types[issue_type] += 1
        statuses[status] += 1
        priorities[priority_name] += 1
        assignees[assignee_name] += 1
        reporters[reporter_name] += 1
        
        for label in issue_labels:
            labels[label] += 1
        
        for comp in issue_components:
            components[comp.get('name', 'Unknown')] += 1
        
        if created:
            created_dates.append(created)
        if resolved:
            resolved_dates.append(resolved)
        
        # Build row for CSV
        rows.append({
            'key': key,
            'summary': summary,
            'issue_type': issue_type,
            'status': status,
            'priority': priority_name,
            'assignee': assignee_name,
            'reporter': reporter_name,
            'created': created,
            'updated': updated,
            'resolved': resolved,
            'labels': ', '.join(issue_labels),
            'components': ', '.join([c.get('name', '') for c in issue_components]),
            'description': description[:500]  # Truncate
        })
    
    # Display analysis
    print(f"\n📊 ISSUE ANALYSIS")
    print(f"\nIssue Types:")
    for itype, count in issue_types.most_common():
        pct = (count / total * 100)
        print(f"   {itype}: {count} ({pct:.1f}%)")
    
    print(f"\nStatuses:")
    for status, count in statuses.most_common():
        pct = (count / total * 100)
        print(f"   {status}: {count} ({pct:.1f}%)")
    
    print(f"\nPriorities:")
    for priority, count in priorities.most_common():
        pct = (count / total * 100)
        print(f"   {priority}: {count} ({pct:.1f}%)")
    
    if labels:
        print(f"\nTop 10 Labels:")
        for label, count in labels.most_common(10):
            print(f"   {label}: {count}")
    
    if components:
        print(f"\nComponents:")
        for comp, count in components.most_common():
            print(f"   {comp}: {count}")
    
    print(f"\nTop Assignees:")
    for assignee, count in assignees.most_common(10):
        print(f"   {assignee}: {count}")
    
    print(f"\nTop Reporters:")
    for reporter, count in reporters.most_common(10):
        print(f"   {reporter}: {count}")
    
    # Export to CSV
    csv_file = 'ksf_issues.csv'
    df = pd.DataFrame(rows)
    df.to_csv(csv_file, index=False)
    print(f"\n✅ Exported to {csv_file}")
    
    # Save analysis summary
    analysis = {
        'total_issues': total,
        'issue_types': dict(issue_types),
        'statuses': dict(statuses),
        'priorities': dict(priorities),
        'labels': dict(labels),
        'components': dict(components),
        'assignees': dict(assignees),
        'reporters': dict(reporters),
        'created_dates': created_dates,
        'resolved_dates': resolved_dates
    }
    
    analysis_file = 'ksf_analysis.json'
    with open(analysis_file, 'w') as f:
        json.dump(analysis, f, indent=2)
    print(f"✅ Analysis saved to {analysis_file}")
    
    # Sample issues
    print(f"\n📋 Sample Issues (first 5):")
    for i, issue in enumerate(issues[:5], 1):
        fields = issue.get('fields', {})
        print(f"\n   {i}. [{issue.get('key')}] {fields.get('summary', 'N/A')[:80]}")
        print(f"      Type: {fields.get('issuetype', {}).get('name', 'N/A')}")
        print(f"      Status: {fields.get('status', {}).get('name', 'N/A')}")
        print(f"      Priority: {fields.get('priority', {}).get('name', 'N/A') if fields.get('priority') else 'None'}")
    
    print("\n" + "=" * 80)
    print("✅ ANALYSIS COMPLETE")
    print("=" * 80)
    print(f"\nFiles created:")
    print(f"   - {csv_file} (tabular data)")
    print(f"   - {analysis_file} (summary statistics)")
    print(f"\nNext steps:")
    print(f"   1. Review {csv_file} for detailed issue list")
    print(f"   2. Update DATA_EXPLORATION_FINDINGS.md with real data")
    print(f"   3. Apply TAM/CSM analysis framework to actual issues")
    print(f"   4. Build Streamlit dashboard with real metrics")
    print()

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 analyze_exported_data.py <json_file>")
        print("Example: python3 analyze_exported_data.py ksf_issues_export.json")
        sys.exit(1)
    
    json_file = sys.argv[1]
    analyze_issues(json_file)

