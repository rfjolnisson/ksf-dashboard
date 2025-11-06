"""
Data loader for KSF issues
Loads and processes the exported Jira data
"""

import json
import pandas as pd
from typing import Dict, List, Any
from datetime import datetime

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

def load_ksf_issues(json_file: str = 'ksf_issues_export.json') -> pd.DataFrame:
    """Load KSF issues from JSON export and return as DataFrame."""
    
    with open(json_file, 'r') as f:
        data = json.load(f)
    
    issues = data.get('issues', [])
    
    rows = []
    for issue in issues:
        key = issue.get('key', '')
        fields = issue.get('fields', {})
        
        # Extract description
        description_raw = fields.get('description', '')
        description = extract_text_from_adf(description_raw)
        
        # Determine team based on issue key and assignee
        assignee_name = fields.get('assignee', {}).get('displayName', 'Unassigned') if fields.get('assignee') else 'Unassigned'
        
        # Derive team
        if key.startswith('KAPI-'):
            team = 'Kaptio'
        elif assignee_name == 'Jon Vignir Gudnason':
            team = 'Kaptio'
        elif 'KTAPI' in fields.get('labels', []):
            team = 'Kaptio'
        elif 'SOQL' in fields.get('labels', []) or 'LWC-Error' in fields.get('labels', []):
            team = 'Kaptio'
        else:
            team = 'Tauck'
        
        # Build row
        row = {
            'key': key,
            'summary': fields.get('summary', ''),
            'issue_type': fields.get('issuetype', {}).get('name', 'Unknown'),
            'status': fields.get('status', {}).get('name', 'Unknown'),
            'priority': fields.get('priority', {}).get('name', 'Undefined') if fields.get('priority') else 'Undefined',
            'assignee': assignee_name,
            'reporter': fields.get('reporter', {}).get('displayName', 'Unknown') if fields.get('reporter') else 'Unknown',
            'team': team,
            'created': fields.get('created', ''),
            'updated': fields.get('updated', ''),
            'resolved': fields.get('resolutiondate', ''),
            'labels': fields.get('labels', []),
            'components': [c.get('name', '') for c in fields.get('components', [])],
            'description': description
        }
        rows.append(row)
    
    df = pd.DataFrame(rows)
    
    # Convert date columns
    for col in ['created', 'updated', 'resolved']:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
    
    return df

def get_issue_statistics(df: pd.DataFrame) -> Dict[str, Any]:
    """Calculate statistics from issues DataFrame."""
    
    total = len(df)
    
    stats = {
        'total_issues': total,
        'by_type': df['issue_type'].value_counts().to_dict(),
        'by_status': df['status'].value_counts().to_dict(),
        'by_priority': df['priority'].value_counts().to_dict(),
        'by_assignee': df['assignee'].value_counts().to_dict(),
        'by_reporter': df['reporter'].value_counts().to_dict(),
        'bug_count': len(df[df['issue_type'] == 'Bug']),
        'bug_percentage': len(df[df['issue_type'] == 'Bug']) / total * 100 if total > 0 else 0,
        'untriaged_count': len(df[df['status'] == 'To Do']),
        'untriaged_percentage': len(df[df['status'] == 'To Do']) / total * 100 if total > 0 else 0,
        'unassigned_count': len(df[df['assignee'] == 'Unassigned']),
        'unassigned_percentage': len(df[df['assignee'] == 'Unassigned']) / total * 100 if total > 0 else 0,
    }
    
    # Label counts
    all_labels = []
    for labels in df['labels']:
        if isinstance(labels, list):
            all_labels.extend(labels)
    
    from collections import Counter
    stats['label_counts'] = dict(Counter(all_labels))
    
    return stats

