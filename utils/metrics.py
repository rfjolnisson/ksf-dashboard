"""
Metrics calculations for TAM/CSM dashboard
"""

from typing import Dict
import pandas as pd

def calculate_deployment_health_score(df: pd.DataFrame) -> int:
    """
    Calculate deployment health score (0-100).
    
    Based on:
    - Bug percentage (lower is better)
    - Triage status (triaged is better)
    - Assignment status (assigned is better)
    - Priority distribution (having priorities is better)
    """
    
    if len(df) == 0:
        return 0
    
    total = len(df)
    score = 100
    
    # Bug penalty: 50% bugs = -30 points, 30% bugs = -15 points
    bug_pct = len(df[df['issue_type'] == 'Bug']) / total * 100
    if bug_pct > 50:
        score -= 30
    elif bug_pct > 40:
        score -= 25
    elif bug_pct > 30:
        score -= 15
    elif bug_pct > 20:
        score -= 10
    
    # Triage penalty: 100% untriaged = -40 points
    untriaged_pct = len(df[df['status'] == 'To Do']) / total * 100
    if untriaged_pct > 90:
        score -= 40
    elif untriaged_pct > 70:
        score -= 30
    elif untriaged_pct > 50:
        score -= 20
    
    # Assignment penalty: 97% unassigned = -20 points
    unassigned_pct = len(df[df['assignee'] == 'Unassigned']) / total * 100
    if unassigned_pct > 90:
        score -= 20
    elif unassigned_pct > 70:
        score -= 15
    elif unassigned_pct > 50:
        score -= 10
    
    # Priority penalty: All undefined = -10 points
    undefined_pct = len(df[df['priority'] == 'Undefined']) / total * 100
    if undefined_pct > 90:
        score -= 10
    elif undefined_pct > 70:
        score -= 5
    
    return max(0, min(100, score))

def get_health_status(score: int) -> tuple:
    """Return status emoji and text based on score."""
    if score >= 90:
        return "🟢", "Ready"
    elif score >= 75:
        return "🟡", "Caution"
    elif score >= 50:
        return "🟠", "At Risk"
    else:
        return "🔴", "Not Ready"

def identify_likely_blockers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify issues that are likely blockers based on keywords.
    """
    
    blocker_keywords = [
        'cannot', 'unable', 'not able', 'error connecting',
        'soql', 'bad gateway', 'not working', 'broken',
        'failed', 'failure', 'crash'
    ]
    
    def is_likely_blocker(row):
        text = f"{row['summary']} {row['description']}".lower()
        return any(keyword in text for keyword in blocker_keywords)
    
    likely_blockers = df[df.apply(is_likely_blocker, axis=1)].copy()
    return likely_blockers

def get_workflow_health(df: pd.DataFrame) -> Dict[str, Dict]:
    """
    Calculate health for each workflow area based on labels.
    """
    
    workflows = {
        'Booking Wizard': ['BookingWizard', 'bookingwizard'],
        'Modify/Transfer': ['Modify', 'Transfer', 'modify', 'transfer'],
        'Payments': ['Payment', 'payment', 'voucher'],
        'Contacts': ['Contact', 'contact', 'household'],
        'Search': ['Search', 'search', 'package'],
        'API/Integration': ['KTAPI', 'API', 'Gateway']
    }
    
    health = {}
    
    for workflow_name, keywords in workflows.items():
        # Count issues with any of these keywords in labels
        count = 0
        for _, row in df.iterrows():
            labels = row['labels'] if isinstance(row['labels'], list) else []
            if any(keyword in labels for keyword in keywords):
                count += 1
        
        # Also check summary
        summary_matches = df[df['summary'].str.contains('|'.join(keywords), case=False, na=False)]
        count += len(summary_matches)
        
        # Determine health status
        if count == 0:
            status = "🟢"
            severity = "Good"
        elif count <= 2:
            status = "🟡"
            severity = "Minor"
        elif count <= 5:
            status = "🟠"
            severity = "Moderate"
        else:
            status = "🔴"
            severity = "Critical"
        
        health[workflow_name] = {
            'count': count,
            'status': status,
            'severity': severity
        }
    
    return health

