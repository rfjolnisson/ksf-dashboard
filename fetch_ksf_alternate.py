#!/usr/bin/env python3
"""
Alternate method to fetch KSF issues - try different API approaches.
The standard search endpoint returns 410, but issues exist (97 confirmed via web UI).
"""

import os
import sys
import json
from typing import Dict, List, Any
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

JIRA_BASE_URL = os.getenv('JIRA_BASE_URL', 'https://tauckdev.atlassian.net')
JIRA_USERNAME = os.getenv('JIRA_USERNAME')
JIRA_API_TOKEN = os.getenv('JIRA_API_TOKEN')
PROJECT_KEY = 'KSF'

auth = HTTPBasicAuth(JIRA_USERNAME, JIRA_API_TOKEN)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def try_api_v2_simple():
    """Try API v2 with minimal parameters."""
    print("\n🔍 Attempt 1: API v2 with simple JQL...")
    url = f"{JIRA_BASE_URL}/rest/api/2/search"
    
    params = {
        "jql": f"project=KSF",
        "maxResults": 10
    }
    
    try:
        response = requests.get(url, auth=auth, headers=headers, params=params)
        print(f"   Status Code: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Success! Total issues: {data.get('total', 0)}")
            return data
        else:
            print(f"   ❌ Failed: {response.status_code} - {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    return None

def try_api_v3_simple():
    """Try API v3 with minimal parameters."""
    print("\n🔍 Attempt 2: API v3 with simple JQL...")
    url = f"{JIRA_BASE_URL}/rest/api/3/search"
    
    params = {
        "jql": f"project=KSF",
        "maxResults": 10
    }
    
    try:
        response = requests.get(url, auth=auth, headers=headers, params=params)
        print(f"   Status Code: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Success! Total issues: {data.get('total', 0)}")
            return data
        else:
            print(f"   ❌ Failed: {response.status_code} - {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    return None

def try_agile_board():
    """Try to find issues via agile board API."""
    print("\n🔍 Attempt 3: Agile board API...")
    
    # First, find boards for this project
    url = f"{JIRA_BASE_URL}/rest/agile/1.0/board"
    params = {"projectKeyOrId": PROJECT_KEY}
    
    try:
        response = requests.get(url, auth=auth, headers=headers, params=params)
        print(f"   Board lookup status: {response.status_code}")
        if response.status_code == 200:
            boards = response.json().get('values', [])
            if boards:
                board_id = boards[0]['id']
                print(f"   Found board: {boards[0]['name']} (ID: {board_id})")
                
                # Get issues from board
                issue_url = f"{JIRA_BASE_URL}/rest/agile/1.0/board/{board_id}/issue"
                issue_response = requests.get(issue_url, auth=auth, headers=headers, params={"maxResults": 10})
                if issue_response.status_code == 200:
                    data = issue_response.json()
                    print(f"   ✅ Success! Total issues: {data.get('total', 0)}")
                    return data
        else:
            print(f"   ❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    return None

def try_post_method():
    """Try POST instead of GET for search."""
    print("\n🔍 Attempt 4: POST method for search...")
    url = f"{JIRA_BASE_URL}/rest/api/2/search"
    
    payload = {
        "jql": "project=KSF",
        "maxResults": 10,
        "fields": ["summary", "status", "assignee", "created"]
    }
    
    try:
        response = requests.post(url, auth=auth, headers=headers, json=payload)
        print(f"   Status Code: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Success! Total issues: {data.get('total', 0)}")
            return data
        else:
            print(f"   ❌ Failed: {response.status_code} - {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    return None

def try_without_order_by():
    """Try without ORDER BY clause."""
    print("\n🔍 Attempt 5: JQL without ORDER BY...")
    url = f"{JIRA_BASE_URL}/rest/api/2/search"
    
    params = {
        "jql": "project=KSF",
        "startAt": 0,
        "maxResults": 10
    }
    
    try:
        response = requests.get(url, auth=auth, headers=headers, params=params)
        print(f"   Status Code: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Success! Total issues: {data.get('total', 0)}")
            return data
        else:
            print(f"   ❌ Failed: {response.status_code} - {response.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    return None

def fetch_all_issues_paginated(initial_response):
    """Fetch all issues using pagination."""
    if not initial_response:
        return []
    
    all_issues = initial_response.get('issues', [])
    total = initial_response.get('total', 0)
    
    print(f"\n📥 Fetching all {total} issues...")
    
    # Determine which endpoint worked
    url = f"{JIRA_BASE_URL}/rest/api/2/search"
    
    start_at = len(all_issues)
    max_results = 100
    
    while start_at < total:
        params = {
            "jql": "project=KSF",
            "startAt": start_at,
            "maxResults": max_results
        }
        
        try:
            response = requests.get(url, auth=auth, headers=headers, params=params)
            if response.status_code == 200:
                data = response.json()
                batch = data.get('issues', [])
                all_issues.extend(batch)
                print(f"   Fetched {len(all_issues)}/{total} issues...")
                start_at += len(batch)
            else:
                print(f"   ⚠️ Pagination failed at {start_at}")
                break
        except Exception as e:
            print(f"   ⚠️ Error during pagination: {e}")
            break
    
    print(f"   ✅ Total fetched: {len(all_issues)}")
    return all_issues

def main():
    print("=" * 80)
    print("KSF ALTERNATE DATA FETCH")
    print("=" * 80)
    print(f"Project: {PROJECT_KEY}")
    print(f"Expected Issues: 97 (confirmed via web UI)")
    print(f"Previous Result: 0 (API returned 410 error)")
    print()
    
    # Try different methods
    methods = [
        try_api_v2_simple,
        try_api_v3_simple,
        try_post_method,
        try_without_order_by,
        try_agile_board
    ]
    
    successful_response = None
    
    for method in methods:
        result = method()
        if result and result.get('total', 0) > 0:
            successful_response = result
            print(f"\n🎉 Found working method: {method.__name__}")
            break
    
    if successful_response:
        # Fetch all issues
        all_issues = fetch_all_issues_paginated(successful_response)
        
        if all_issues:
            # Save to file
            output_file = 'ksf_issues_raw_complete.json'
            with open(output_file, 'w') as f:
                json.dump({
                    'total': len(all_issues),
                    'fetched_at': str(requests.utils.now()),
                    'jql': 'project=KSF',
                    'issues': all_issues
                }, f, indent=2)
            print(f"\n✅ Saved {len(all_issues)} issues to {output_file}")
            
            # Quick analysis
            print("\n📊 Quick Analysis:")
            
            issue_types = {}
            statuses = {}
            priorities = {}
            
            for issue in all_issues[:10]:  # Sample first 10
                fields = issue.get('fields', {})
                
                issue_type = fields.get('issuetype', {}).get('name', 'Unknown')
                issue_types[issue_type] = issue_types.get(issue_type, 0) + 1
                
                status = fields.get('status', {}).get('name', 'Unknown')
                statuses[status] = statuses.get(status, 0) + 1
                
                priority = fields.get('priority', {})
                if priority:
                    pri_name = priority.get('name', 'None')
                    priorities[pri_name] = priorities.get(pri_name, 0) + 1
            
            print("\n   Sample Issue Types (first 10):")
            for t, count in issue_types.items():
                print(f"      {t}: {count}")
            
            print("\n   Sample Statuses (first 10):")
            for s, count in statuses.items():
                print(f"      {s}: {count}")
            
            print("\n   Sample Issues:")
            for i, issue in enumerate(all_issues[:3], 1):
                fields = issue.get('fields', {})
                print(f"\n   {i}. [{issue.get('key')}] {fields.get('summary', 'N/A')[:80]}")
                print(f"      Type: {fields.get('issuetype', {}).get('name', 'N/A')}")
                print(f"      Status: {fields.get('status', {}).get('name', 'N/A')}")
            
            print("\n" + "=" * 80)
            print("✅ SUCCESS - Data retrieved!")
            print("=" * 80)
            print("\nNext: Re-run main analysis with this data")
            return True
        
    else:
        print("\n❌ All methods failed to retrieve issues")
        print("\nPossible solutions:")
        print("1. Check API token permissions")
        print("2. Verify project access rights")
        print("3. Contact Jira administrator")
        print("4. Export data manually from web UI")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

