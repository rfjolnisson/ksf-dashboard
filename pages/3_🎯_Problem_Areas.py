"""
Problem Areas Analysis Page
Identify workflow hotspots and component issues
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_ksf_issues, get_issue_statistics
from utils.metrics import get_workflow_health, identify_likely_blockers
from utils.visualizations import create_label_chart, create_bar_chart

st.set_page_config(page_title="Problem Areas", page_icon="🎯", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = load_ksf_issues()
    stats = get_issue_statistics(df)
    return df, stats

df, stats = load_data()

# Header
st.title("🎯 Problem Area Analysis")
st.markdown("### Workflow Hotspots & Component Issues")

# Workflow Health
st.markdown("## 🔧 Workflow Health Status")

workflow_health = get_workflow_health(df)

cols = st.columns(3)
for i, (workflow, health) in enumerate(workflow_health.items()):
    with cols[i % 3]:
        # Color coding
        if health['severity'] == 'Critical':
            color = "#ffe6e6"
            border = "#cc0000"
        elif health['severity'] == 'Moderate':
            color = "#fff9e6"
            border = "#cc9900"
        elif health['severity'] == 'Minor':
            color = "#fffef6"
            border = "#cccc00"
        else:
            color = "#e6ffe6"
            border = "#00cc00"
        
        st.markdown(f"""
        <div style="padding: 1.5rem; background-color: {color}; border-radius: 0.75rem; border-left: 5px solid {border}; margin-bottom: 1rem; height: 180px;">
            <div style="font-size: 3rem; text-align: center; margin-bottom: 0.5rem;">{health['status']}</div>
            <div style="font-weight: bold; font-size: 1.2rem; text-align: center; margin-bottom: 0.5rem;">{workflow}</div>
            <div style="text-align: center; font-size: 1.5rem; color: #333; font-weight: bold;">{health['count']} issues</div>
            <div style="text-align: center; font-size: 1rem; color: #666; margin-top: 0.5rem;">{health['severity']} Risk</div>
        </div>
        """, unsafe_allow_html=True)

# Labels Analysis
st.markdown("---")
st.markdown("## 🏷️ Issues by Label/Theme")

if stats['label_counts']:
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.plotly_chart(create_label_chart(stats['label_counts'], top_n=15), use_container_width=True)
    
    with col2:
        st.markdown("### Label Insights")
        
        top_labels = sorted(stats['label_counts'].items(), key=lambda x: x[1], reverse=True)[:10]
        
        for label, count in top_labels:
            pct = count / len(df) * 100
            
            # Highlight critical areas
            if label in ['BookingWizard', 'KTAPI', 'Modify']:
                st.error(f"🔴 **{label}:** {count} issues ({pct:.1f}%) - Critical workflow")
            elif label in ['ToastError', 'LWC-Error']:
                st.warning(f"🟡 **{label}:** {count} issues ({pct:.1f}%) - Error handling")
            else:
                st.info(f"**{label}:** {count} issues ({pct:.1f}%)")
else:
    st.info("No label data available")

# Likely Blockers
st.markdown("---")
st.markdown("## 🚫 Likely Blocker Issues")

blockers = identify_likely_blockers(df)

if len(blockers) > 0:
    st.warning(f"⚠️ Identified {len(blockers)} issues that are likely blockers based on keywords")
    
    st.markdown("""
    **Blocker Criteria:** Issues containing keywords like:
    - "cannot", "unable", "not able"
    - "error connecting", "bad gateway"
    - "SOQL", "not working", "broken"
    - "failed", "crash"
    """)
    
    # Show blocker issues
    for idx, row in blockers.head(15).iterrows():
        with st.expander(f"🚫 [{row['key']}] {row['summary']}", expanded=False):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown(f"**Type:** {row['issue_type']}")
                st.markdown(f"**Reporter:** {row['reporter']}")
            
            with col2:
                st.markdown(f"**Status:** {row['status']}")
                st.markdown(f"**Priority:** {row['priority']}")
            
            with col3:
                st.markdown(f"**Assignee:** {row['assignee']}")
                if row['labels']:
                    st.markdown(f"**Labels:** {', '.join(row['labels'])}")
            
            if row['description']:
                st.markdown("**Why flagged:**")
                st.markdown(row['description'][:300] + "...")
            
            st.markdown(f"[View in Jira →](https://tauckdev.atlassian.net/browse/{row['key']})")
    
    if len(blockers) > 15:
        st.info(f"Showing 15 of {len(blockers)} likely blockers. Use Issue Tracker to see all.")
else:
    st.success("✅ No obvious blocker keywords found (but manual review still needed)")

# Critical Issues Breakdown
st.markdown("---")
st.markdown("## 🔥 Critical Areas Requiring Attention")

critical_areas = [
    {
        "name": "Booking Wizard (6 issues)",
        "severity": "🔴 Critical",
        "description": "Core booking flow has multiple issues",
        "issues": ["KSF-37: Auto Select when no cabins",
                  "KSF-33: Component not assigned to cabin",
                  "KSF-30: Monthly Price Calendar Error"]
    },
    {
        "name": "KTAPI Integration (5 issues)",
        "severity": "🔴 Critical",
        "description": "API integration failures and gateway errors",
        "issues": ["KSF-94: Error connecting to KTAPI",
                  "KSF-31: Bad Gateway Error Package Search",
                  "KSF-73: Bad Gateway adding hotels"]
    },
    {
        "name": "Modify/Transfer Flow (7 issues)",
        "severity": "🔴 Critical",
        "description": "Post-booking modifications not working",
        "issues": ["KSF-82: Modify on Water Tour - Deckplan Flow broken",
                  "KSF-84: Modify results in TBD passengers",
                  "KSF-85: Error when Transferring"]
    },
    {
        "name": "SOQL Governor Limits (1 issue)",
        "severity": "🔴 Critical - Scalability",
        "description": "System hitting Salesforce query limits",
        "issues": ["KSF-95: SOQL 101: Too Many SQL Queries"]
    },
    {
        "name": "Error Handling (9 issues)",
        "severity": "🟡 Moderate",
        "description": "Poor error messages, toast errors, LWC errors",
        "issues": ["Multiple ToastError and LWC-Error issues"]
    }
]

for area in critical_areas:
    with st.expander(f"{area['severity']} **{area['name']}**", expanded=(area['severity'].startswith('🔴'))):
        st.markdown(f"**Assessment:** {area['description']}")
        st.markdown("**Sample Issues:**")
        for issue in area['issues']:
            st.markdown(f"- {issue}")

# Component Heat Map
st.markdown("---")
st.markdown("## 📊 Issue Distribution by Type")

type_counts = stats['by_type']
col1, col2 = st.columns([2, 1])

with col1:
    fig = create_bar_chart(type_counts, "Issues by Type", color='#ff6b6b')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("### Type Analysis")
    
    total = stats['total_issues']
    for issue_type, count in type_counts.items():
        pct = count / total * 100
        
        if issue_type == 'Bug' and pct > 40:
            st.error(f"🔴 **{issue_type}:** {count} ({pct:.1f}%)")
            st.caption("Too high for production")
        elif pct > 30:
            st.warning(f"🟡 **{issue_type}:** {count} ({pct:.1f}%)")
        else:
            st.info(f"**{issue_type}:** {count} ({pct:.1f}%)")

# Recommendations
st.markdown("---")
st.markdown("## 💡 Recommended Actions")

st.markdown("""
### Immediate Priority (P1 - Blocker)
1. **Triage all KTAPI integration issues** - System cannot function without stable API
2. **Fix SOQL governor limit issue (KSF-95)** - Will fail at scale
3. **Resolve Booking Wizard blockers** - Core functionality broken
4. **Address Modify/Transfer flow** - Critical for operations

### High Priority (P2 - Critical)
5. **Fix Financial Summary errors** (KSF-49, KSF-53) - Money matters
6. **Resolve Hotel On Own booking** (KSF-50) - Customer impact
7. **Address payment screen issues** - Revenue impact

### Medium Priority (P3 - Major)
8. **Improve error handling** - Better user experience
9. **Fix passenger grid issues** - Data integrity
10. **Address contact management bugs** - Data quality

### Review & Document (P4 - Minor)
11. **Evaluate all 35 improvement requests** - Post-launch enhancements
12. **Assess 11 feature requests** - Phase 2 roadmap
13. **Complete 5 tasks** - Process improvements
""")

st.caption("Problem Areas Analysis | Workflow health assessment and issue clustering")

