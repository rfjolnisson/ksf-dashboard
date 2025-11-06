"""
TAM/CSM Insights Page
Strategic recommendations and action plan
"""

import streamlit as st
import sys
from pathlib import Path
from datetime import datetime, timedelta

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_ksf_issues, get_issue_statistics
from utils.metrics import calculate_deployment_health_score

st.set_page_config(page_title="TAM/CSM Insights", page_icon="🎯", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = load_ksf_issues()
    stats = get_issue_statistics(df)
    return df, stats

df, stats = load_data()
health_score = calculate_deployment_health_score(df)

# Header
st.title("🎯 TAM/CSM Strategic Insights")
st.markdown("### Deployment Readiness & Action Plan")

# Triage Urgency
st.markdown("## ⏰ Triage Urgency Assessment")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background-color: #ffe6e6; border-radius: 1rem; border: 3px solid #cc0000;">
        <div style="font-size: 4rem;">⏳</div>
        <div style="font-size: 2rem; font-weight: bold;">101</div>
        <div style="font-size: 1rem; color: #666;">Untriaged Issues</div>
        <div style="margin-top: 1rem; font-weight: bold; color: #cc0000;">100% NEED TRIAGE</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background-color: #ffe6e6; border-radius: 1rem; border: 3px solid #cc0000;">
        <div style="font-size: 4rem;">👤</div>
        <div style="font-size: 2rem; font-weight: bold;">98</div>
        <div style="font-size: 1rem; color: #666;">Unassigned Issues</div>
        <div style="margin-top: 1rem; font-weight: bold; color: #cc0000;">97% NO OWNER</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background-color: #ffe6e6; border-radius: 1rem; border: 3px solid #cc0000;">
        <div style="font-size: 4rem;">🚫</div>
        <div style="font-size: 2rem; font-weight: bold;">0</div>
        <div style="font-size: 1rem; color: #666;">Issues Resolved</div>
        <div style="margin-top: 1rem; font-weight: bold; color: #cc0000;">0% COMPLETE</div>
    </div>
    """, unsafe_allow_html=True)

# Timeline to Readiness
st.markdown("---")
st.markdown("## 📅 Timeline to Deployment Readiness")

st.warning("""
### Current Assessment: 4-6 Week Delay Needed

Based on the 101 untriaged issues with 49.5% bug rate, the recommended timeline:
""")

timeline = [
    ("Week 1", "Emergency Triage", "Classify all 101 issues, identify ~10-15 P1 blockers, assign owners", "🔴 Critical"),
    ("Weeks 2-3", "Fix P1 Blockers", "Resolve all deployment-blocking issues, daily standups", "🔴 Critical"),
    ("Week 4", "Fix P2 Critical", "Address critical issues or document workarounds", "🟡 Important"),
    ("Week 5", "Targeted Re-Test", "Bring back testers to verify fixes on problem areas", "🟡 Important"),
    ("Week 6+", "Limited Pilot", "Deploy to 5-10 power users, monitor closely", "🟢 Validation"),
]

for week, phase, description, priority in timeline:
    with st.expander(f"{priority} **{week}: {phase}**", expanded=True):
        st.markdown(f"**Activities:** {description}")

# Success Criteria
st.markdown("---")
st.markdown("## ✅ Success Criteria Checklist")

criteria = [
    ("All P1 blocker issues resolved and verified", False, "Must have - cannot deploy without"),
    ("80%+ of P2 critical issues resolved", False, "Remaining 20% have documented workarounds"),
    ("Core workflows 100% functional", False, "Booking, Modify, Payments, Search all work"),
    ("No SOQL governor limit issues", False, "Code refactored to handle scale"),
    ("API integration stable", False, "No Bad Gateway or connection errors"),
    ("Bug rate reduced to <30%", False, "Currently 49.5% - too high"),
    ("Tester confidence restored", False, "Re-test shows significant improvement"),
    ("Support team trained on known issues", False, "Can handle day-one calls"),
    ("Rollback plan tested", False, "Can revert if needed"),
    ("Executive sponsor approval", False, "Stakeholder buy-in achieved"),
]

col1, col2 = st.columns([3, 2])

with col1:
    for criterion, met, note in criteria:
        status = "✅" if met else "❌"
        st.markdown(f"{status} **{criterion}**")
        if note:
            st.caption(f"   _{note}_")

with col2:
    completed = sum(1 for _, met, _ in criteria if met)
    total = len(criteria)
    pct = (completed / total * 100)
    
    st.markdown(f"""
    <div style="text-align: center; padding: 2rem; background-color: #f9f9f9; border-radius: 1rem;">
        <div style="font-size: 3rem; font-weight: bold;">{completed}/{total}</div>
        <div style="font-size: 1.2rem; color: #666;">Criteria Met</div>
        <div style="margin-top: 1rem; font-size: 2rem; font-weight: bold; color: {'#cc0000' if pct < 50 else '#cc9900' if pct < 80 else '#00cc00'};">{pct:.0f}%</div>
    </div>
    """, unsafe_allow_html=True)

# Recommended Actions
st.markdown("---")
st.markdown("## 📋 Recommended Actions (Next 7 Days)")

days = [
    ("Day 1 (Today)", [
        "Share TAM analysis with Tauck executive sponsor",
        "Request emergency triage session within 48 hours",
        "Set up daily standup cadence for remediation",
        "Create issue tracking dashboard (this tool!)",
    ], "🔴"),
    ("Day 2-3 (Triage)", [
        "Conduct 4-hour triage war room with all stakeholders",
        "Classify all 101 issues as P1/P2/P3/P4",
        "Assign all P1 and P2 issues to specific owners",
        "Get firm commitment on resolution timeline from engineering",
    ], "🔴"),
    ("Day 4-5 (Validation)", [
        "Validate prioritization with original testers",
        "Interview testers on coverage gaps",
        "Document workarounds for P2 issues that can't be fixed quickly",
        "Create testing plan for verifying fixes",
    ], "🟡"),
    ("Day 6-7 (Progress)", [
        "Review first week's resolution progress",
        "Escalate any stalled P1 blockers",
        "Update executive sponsor on timeline",
        "Adjust remediation plan based on actual velocity",
    ], "🟡"),
]

for day, actions, priority in days:
    with st.expander(f"{priority} **{day}**", expanded=(priority == "🔴")):
        for action in actions:
            st.markdown(f"- {action}")

# Stakeholder Communication
st.markdown("---")
st.markdown("## 💬 Stakeholder Communication Templates")

tab1, tab2, tab3 = st.tabs(["Executive Message", "Engineering Message", "Tester Message"])

with tab1:
    st.markdown("### For Tauck Executive Sponsor")
    st.code("""
Subject: KSF User Testing Results - Timeline Impact

Hi [Executive],

Our team completed initial user testing of the KAPI Salesforce implementation. 
The good news: 4 engaged testers provided 101 detailed issues - excellent feedback.

The challenge: 50 are bugs (target <30%), and none have been triaged or assigned yet.

KEY FINDINGS:
- 101 total issues (50 bugs, 35 improvements, 11 features)
- 0 issues prioritized or assigned
- Core workflows impacted: Booking Wizard, Modify, Payments
- SOQL governor limits being hit (scalability concern)

RECOMMENDATION:
Delay go-live by 4-6 weeks to:
1. Emergency triage this week (identify ~10-15 blockers)
2. Fix P1 blockers (2-3 weeks)
3. Re-test with users (1 week)
4. Limited pilot (2 weeks)

Let's discuss next steps - can we schedule 30 minutes this week?

[Your Name]
TAM, Kaptio
    """, language="text")

with tab2:
    st.markdown("### For Kaptio Engineering")
    st.code("""
Subject: KSF Testing - Need Emergency Triage

Team,

Tauck's user testing found 101 issues. We need to triage ASAP to identify blockers 
and create a fix timeline.

CRITICAL AREAS:
- KTAPI integration (5 Bad Gateway errors)
- SOQL governor limits (KSF-95 - scalability bomb)
- Booking Wizard core bugs (6 issues)
- Modify/Transfer flow broken (7 issues)

REQUEST:
4-hour war room triage session in next 48 hours with:
- Engineering lead
- QA lead
- Tauck stakeholders
- TAM (me)

GOAL:
- Classify all 101 as P1/P2/P3/P4
- Assign P1/P2 to owners
- Get timeline for P1 resolution

Can you coordinate your team's availability?

[Your Name]
    """, language="text")

with tab3:
    st.markdown("### For Tauck Testing Team")
    st.code("""
Subject: Thank You + Next Steps

Team,

THANK YOU for the incredibly thorough testing! 101 issues documented - 
this is exactly what we need to make the system better.

WHAT WE FOUND:
- Amber: 51 issues 🌟
- Sandy: 27 issues
- Jared: 18 issues
- Michelle: 5 issues

NEXT STEPS:
1. This week: We'll triage with engineering to identify blockers
2. 2-3 weeks: Engineering fixes critical issues
3. Then: We'll bring you back to re-test (probably in 3-4 weeks)

QUESTION FOR YOU:
Can you help us understand:
- Which workflows did each person focus on?
- Are there any scenarios that weren't tested?
- Any areas where you ran out of time?

We'll schedule a 30-min debrief to capture your insights.

Thank you again for your dedication!

[Your Name]
    """, language="text")

# Risk Assessment
st.markdown("---")
st.markdown("## ⚠️ Risk Assessment")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔴 High Risks")
    st.error("""
    **If we deploy now:**
    - Users encounter 50+ bugs in production
    - Core workflows fail (booking, modify)
    - System hits SOQL limits at scale
    - Support team overwhelmed
    - User confidence damaged
    - Rollback required = wasted effort
    
    **Probability:** 95%
    **Impact:** Severe
    """)

with col2:
    st.markdown("### 🟢 Mitigation Strategy")
    st.success("""
    **If we delay and fix:**
    - Identify and fix ~10-15 true blockers
    - Test fixes with original testers
    - Limited pilot with power users
    - Support team prepared
    - Confident, successful launch
    - User adoption + satisfaction
    
    **Recommended:** 4-6 week delay
    **Outcome:** Successful deployment
    """)

st.caption("TAM/CSM Insights | Strategic recommendations and deployment readiness planning")

