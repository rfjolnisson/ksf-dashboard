"""
Executive Overview Page
High-level deployment readiness view for stakeholders
"""

import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_ksf_issues, get_issue_statistics
from utils.metrics import calculate_deployment_health_score, get_health_status, get_workflow_health
from utils.visualizations import create_pie_chart, create_gauge_chart

st.set_page_config(page_title="Executive Overview", page_icon="📊", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = load_ksf_issues()
    stats = get_issue_statistics(df)
    return df, stats

df, stats = load_data()

# Header
st.title("📊 Executive Overview")
st.markdown("### Deployment Readiness Assessment")

# Health Score
health_score = calculate_deployment_health_score(df)
status_emoji, status_text = get_health_status(health_score)

col1, col2, col3 = st.columns([2, 2, 3])

with col1:
    st.markdown(f"""
    <div style="text-align: center; padding: 2rem; background-color: {'#ffe6e6' if health_score < 50 else '#fff9e6' if health_score < 75 else '#e6ffe6'}; border-radius: 1rem;">
        <div style="font-size: 4rem;">{status_emoji}</div>
        <div style="font-size: 3rem; font-weight: bold;">{health_score}/100</div>
        <div style="font-size: 1.5rem; color: #666;">Deployment Health</div>
        <div style="font-size: 1.2rem; margin-top: 1rem; font-weight: bold; color: {'#cc0000' if health_score < 50 else '#cc9900' if health_score < 75 else '#00cc00'};">{status_text.upper()}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.plotly_chart(create_gauge_chart(health_score, "Health Score"), use_container_width=True)

with col3:
    st.markdown("### Critical Statistics")
    st.metric("Total Issues", stats['total_issues'])
    st.metric("Bugs", f"{stats['bug_count']} ({stats['bug_percentage']:.1f}%)", 
             help="Target: <30% for production-ready system")
    st.metric("Un-triaged", f"{stats['untriaged_count']} ({stats['untriaged_percentage']:.0f}%)",
             help="All issues remain in 'To Do' status")
    st.metric("Unassigned", f"{stats['unassigned_count']} ({stats['unassigned_percentage']:.0f}%)",
             help="No development resources allocated")

# Issue Distribution
st.markdown("---")
st.markdown("## Issue Type Distribution")

col1, col2 = st.columns(2)

with col1:
    # Pie chart
    issue_colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4']
    fig = create_pie_chart(stats['by_type'], "Issues by Type", issue_colors)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### Analysis")
    
    bug_pct = stats['bug_percentage']
    improvement_pct = stats['by_type'].get('Improvement', 0) / stats['total_issues'] * 100
    
    if bug_pct > 40:
        st.error(f"🔴 **High Bug Rate:** {bug_pct:.1f}% (Target: <30%)")
        st.markdown("**Impact:** System maturity is below acceptable threshold for production.")
    
    if improvement_pct > 30:
        st.warning(f"🟡 **Many Improvements:** {improvement_pct:.1f}%")
        st.markdown("**Impact:** Users finding UX issues - may indicate training gaps or poor design.")
    
    st.info(f"""
    **Issue Breakdown:**
    - **{stats['by_type'].get('Bug', 0)} Bugs** - Defects found during testing
    - **{stats['by_type'].get('Improvement', 0)} Improvements** - UX enhancement requests
    - **{stats['by_type'].get('New Feature', 0)} Features** - Missing capabilities
    - **{stats['by_type'].get('Task', 0)} Tasks** - Follow-up actions
    """)

# Top 5 Red Flags
st.markdown("---")
st.markdown("## 🚨 Top 5 Red Flags")

red_flags = [
    {
        "title": "Zero Triage Progress",
        "description": "All 101 issues remain in 'To Do' status with no priorities assigned.",
        "impact": "Cannot assess deployment readiness or create remediation timeline.",
        "severity": "🔴 Critical"
    },
    {
        "title": "49.5% Bug Rate",
        "description": "Half of all issues are defects (target: <30% for production).",
        "impact": "Indicates insufficient QA and system immaturity.",
        "severity": "🔴 Critical"
    },
    {
        "title": "97% Unassigned",
        "description": "Only 3 of 101 issues have been assigned to developers.",
        "impact": "No visible development capacity allocated to fixes.",
        "severity": "🔴 Critical"
    },
    {
        "title": "Core Workflows Broken",
        "description": "Booking Wizard (6 issues), Modify flow (5 issues), KTAPI errors (5 issues).",
        "impact": "Critical functionality not working - cannot deploy.",
        "severity": "🔴 Critical"
    },
    {
        "title": "SOQL Governor Limits",
        "description": "Issue KSF-95 shows system hitting Salesforce query limits.",
        "impact": "Will fail at scale - requires code refactoring.",
        "severity": "🔴 Critical"
    }
]

for i, flag in enumerate(red_flags, 1):
    with st.expander(f"{i}. {flag['severity']} {flag['title']}", expanded=(i<=2)):
        st.markdown(f"**Description:** {flag['description']}")
        st.markdown(f"**Impact:** {flag['impact']}")

# Go/No-Go Assessment
st.markdown("---")
st.markdown("## 🚦 Go/No-Go Assessment")

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("""
    <div style="text-align: center; padding: 3rem; background-color: #ffe6e6; border-radius: 1rem; border: 3px solid #cc0000;">
        <div style="font-size: 5rem;">🔴</div>
        <div style="font-size: 2rem; font-weight: bold; color: #cc0000;">NOT READY</div>
        <div style="margin-top: 1rem; font-size: 1.1rem;">For Production Deployment</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("### Criteria Not Met")
    st.markdown("""
    - ❌ **All P1 issues resolved** - Not yet triaged
    - ❌ **Core workflows 100% functional** - Multiple failures
    - ❌ **Bug rate <30%** - Currently 49.5%
    - ❌ **Issues prioritized** - All "Undefined" priority
    - ❌ **Issues assigned** - 97% unassigned
    - ❌ **No scalability issues** - SOQL limits being hit
    - ❌ **API integration stable** - Multiple gateway errors
    
    **Recommendation:** Delay go-live by **4-6 weeks minimum**
    """)

# Workflow Health
st.markdown("---")
st.markdown("## 🎯 Workflow Health Status")

workflow_health = get_workflow_health(df)

cols = st.columns(3)
for i, (workflow, health) in enumerate(workflow_health.items()):
    with cols[i % 3]:
        st.markdown(f"""
        <div style="padding: 1rem; background-color: {'#ffe6e6' if health['severity'] == 'Critical' else '#fff9e6' if health['severity'] == 'Moderate' else '#fffef6' if health['severity'] == 'Minor' else '#e6ffe6'}; border-radius: 0.5rem; margin-bottom: 1rem;">
            <div style="font-size: 2rem; text-align: center;">{health['status']}</div>
            <div style="font-weight: bold; text-align: center;">{workflow}</div>
            <div style="text-align: center; color: #666;">{health['count']} issues</div>
            <div style="text-align: center; font-size: 0.9rem; color: #888;">{health['severity']}</div>
        </div>
        """, unsafe_allow_html=True)

# Recommended Next Steps
st.markdown("---")
st.markdown("## 📋 Recommended Next Steps (Next 7 Days)")

steps = [
    ("Day 1", "Share analysis with Tauck executive sponsor", "🔴"),
    ("Day 1", "Request emergency triage session within 48 hours", "🔴"),
    ("Day 2-3", "Conduct 4-hour triage war room - classify all issues P1-P4", "🔴"),
    ("Day 2-3", "Assign all P1/P2 issues to owners with target dates", "🔴"),
    ("Day 4-5", "Validate prioritization with testers", "🟡"),
    ("Day 4-5", "Document workarounds for P2 issues", "🟡"),
    ("Day 6-7", "Review resolution progress and update timeline", "🟡"),
]

for day, action, priority in steps:
    st.markdown(f"{priority} **{day}:** {action}")

# Footer
st.markdown("---")
st.caption("Executive Overview | Data: 101 issues from KSF project | TAM/CSM Analysis")

