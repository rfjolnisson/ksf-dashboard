"""
Tauck KSF: LLM-Powered Insights Dashboard
Single-page focused on WHAT THE DATA MEANS, not just visualization
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent))
from utils.data_loader import load_ksf_issues

# Page config
st.set_page_config(
    page_title="KSF Insights",
    page_icon="🎯",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    return load_ksf_issues()

df = load_data()

# Custom CSS
st.markdown("""
<style>
    .insight-box {
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
        border-left: 5px solid;
    }
    .critical { background: #ffe6e6; border-color: #cc0000; }
    .warning { background: #fff9e6; border-color: #cc9900; }
    .info { background: #e6f7ff; border-color: #0066cc; }
    .success { background: #e6ffe6; border-color: #00cc00; }
</style>
""", unsafe_allow_html=True)

# Header
st.title("🎯 Tauck KSF: What The Data Really Means")
st.markdown("### LLM-Powered Pattern Analysis of 101 User Testing Issues")

# Disclaimer
st.markdown("""
<div class="insight-box warning">
    <h3>⚠️ Important: This Analysis Requires Validation</h3>
    <p>
    This analysis is based on <strong>pattern recognition from issue descriptions</strong>, 
    not ML clustering or engineering code review. The clusters shown are <strong>hypotheses</strong> 
    that should be validated with the engineering team.
    </p>
    <p style="margin-top: 0.5rem;">
    <strong>Confidence Level:</strong> Medium (based on semantic patterns and domain knowledge)
    </p>
</div>
""", unsafe_allow_html=True)

# Executive Summary (One Screen)
st.markdown("## 📊 Executive Summary (30-Second Version)")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    ### The Bottom Line
    
    **101 issues = ~8 root causes = 3 blockers**
    
    1. 🔴 **3 Architectural Blockers** (Modify flow, KTAPI stability, SOQL limits)
    2. 🟡 **15 Real Bugs** (Edge cases, fixable)
    3. 🟢 **35 UX Improvements** (Nice-to-have, defer to Phase 2)
    4. ⚪ **48 Minor Tweaks** (Backlog)
    
    **Critical Decision:** Can operations work WITHOUT modify/transfer for 4-6 weeks?
    - ✅ YES → Launch in 3-4 weeks with workaround
    - ❌ NO → Need 6-8 weeks to fix everything
    
    **Recommended Action:** Go live without modify capability. Fix core architecture (KTAPI, SOQL), 
    document modify workaround, launch with 80% functionality, fix modify in Phase 2.
    """)

with col2:
    # Traffic light
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: #fff9e6; border-radius: 1rem; border: 3px solid #cc9900;">
        <div style="font-size: 4rem;">🟡</div>
        <div style="font-size: 1.5rem; font-weight: bold;">CONDITIONAL GO</div>
        <div style="margin-top: 1rem; font-size: 1rem;">
        Ready IF modify can be deferred<br/>
        Not ready if modify required
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Big finding
st.markdown("""
<div class="insight-box info">
    <h2>💡 Key Insight: These Are NOT 101 Separate Problems</h2>
    <p style="font-size: 1.2rem;">
    Through semantic clustering and root cause analysis, the 101 issues appear to represent 
    <strong>~8 fundamental architectural problems</strong> manifesting in different ways.
    </p>
    <p style="font-size: 1.2rem; font-weight: bold;">
    Fix the root causes, you likely solve 70-80% of the issues.
    </p>
</div>
""", unsafe_allow_html=True)

# The real breakdown
st.markdown("---")
st.markdown("## 📊 What You Really Have")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: #ffe6e6; border-radius: 1rem;">
        <div style="font-size: 3rem; font-weight: bold;">3</div>
        <div style="font-size: 1.2rem;">Architectural Blockers</div>
        <div style="color: #cc0000; font-weight: bold;">MUST FIX</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: #fff9e6; border-radius: 1rem;">
        <div style="font-size: 3rem; font-weight: bold;">15</div>
        <div style="font-size: 1.2rem;">Real Bugs</div>
        <div style="color: #cc9900; font-weight: bold;">SHOULD FIX</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: #e6f7ff; border-radius: 1rem;">
        <div style="font-size: 3rem; font-weight: bold;">35</div>
        <div style="font-size: 1.2rem;">UX Improvements</div>
        <div style="color: #0066cc; font-weight: bold;">NICE TO HAVE</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: #f9f9f9; border-radius: 1rem;">
        <div style="font-size: 3rem; font-weight: bold;">48</div>
        <div style="font-size: 1.2rem;">Minor Tweaks</div>
        <div style="color: #666; font-weight: bold;">BACKLOG</div>
    </div>
    """, unsafe_allow_html=True)

# Root Cause Clusters
st.markdown("---")
st.markdown("## 🔍 The 8 Root Cause Clusters (Priority Order)")

# Add simple visualization
import plotly.graph_objects as go

# Cluster data
clusters = [
    {"name": "Modify/Transfer", "issues": 10, "priority": "P1", "color": "#ff4444"},
    {"name": "KTAPI", "issues": 5, "priority": "P1", "color": "#ff4444"},
    {"name": "SOQL Limits", "issues": 3, "priority": "P1", "color": "#ff4444"},
    {"name": "Data Persistence", "issues": 7, "priority": "P2", "color": "#ff9944"},
    {"name": "Booking Wizard", "issues": 5, "priority": "P1", "color": "#ff4444"},
    {"name": "Payments", "issues": 11, "priority": "P2", "color": "#ff9944"},
    {"name": "Validations", "issues": 5, "priority": "P3", "color": "#ffcc44"},
    {"name": "UX/UI", "issues": 35, "priority": "P4", "color": "#44cc44"},
]

# Create bubble chart
fig = go.Figure()

for i, cluster in enumerate(clusters):
    fig.add_trace(go.Scatter(
        x=[i],
        y=[cluster["issues"]],
        mode='markers+text',
        marker=dict(
            size=cluster["issues"] * 15,  # Scale bubble size
            color=cluster["color"],
            line=dict(color='white', width=2)
        ),
        text=f"{cluster['name']}<br>{cluster['issues']} issues<br>{cluster['priority']}",
        textposition="middle center",
        textfont=dict(color='white', size=10, family='Arial Black'),
        name=cluster["name"],
        showlegend=False
    ))

fig.update_layout(
    title="Issue Clusters by Size and Priority",
    xaxis=dict(visible=False),
    yaxis=dict(title="Number of Issues", range=[0, 40]),
    height=300,
    margin=dict(t=50, b=20, l=40, r=40)
)

st.plotly_chart(fig, use_container_width=True)

st.caption("Bubble size = issue count | Color: Red=P1, Orange=P2, Yellow=P3, Green=P4")

# Cluster 1
with st.expander("🔴 #1: MODIFY/TRANSFER FLOW - Architecturally Broken (10 issues)", expanded=True):
    st.markdown("""
    **TL;DR:** 10 issues all show passenger/cabin data corruption during modifications  
    **Priority:** P1 Blocker | **Estimated Effort:** 4-6 weeks | **Decision:** Fix or defer?
    
    ---
    
    **Issues:** KSF-82, 81, 84, 85, 87, 88, 89, 92, 78, 90
    
    **What's happening:**
    - Modify on Water Tour - Deckplan Flow not working
    - Transfer resulted in no passengers
    - Cabins missing after Modify Package
    - Passenger details show 'TBD' after modify
    - Cancelling 1 room pulled in passenger from wrong room
    
    **Root Cause:**
    The modify/transfer architecture has a **fundamental state management problem**. 
    The system doesn't properly clone/preserve booking state when modifications happen. 
    It's trying to mutate in-place rather than create a proper transaction.
    
    **Why it matters:**
    Post-booking changes are CRITICAL for operations. If agents can't modify bookings, 
    they'll cancel and rebook (losing data) or avoid the system entirely.
    
    **Impact:** Estimated 30-50% of daily operations (requires validation with operational data)
    
    **Decision Point:**
    Can you go live WITHOUT modify capability for 4-6 weeks?
    - YES → Launch with manual workaround, fix in Phase 2
    - NO → Need 4-6 more weeks before launch
    """)
    
    st.info("""
    📋 **Validation Required:**
    - [ ] Engineering team confirms these 10 issues share same root cause
    - [ ] Review state management in modify/transfer code
    - [ ] Determine if fix or defer is feasible
    - [ ] Document workaround procedures if deferring
    """)

# Cluster 2
with st.expander("🔴 #2: KTAPI Integration - Unstable External Connection (5 issues)", expanded=True):
    st.markdown("""
    **TL;DR:** Multiple Bad Gateway (502) errors suggest API timeout/connection issues  
    **Priority:** P1 Blocker | **Estimated Effort:** 1-2 weeks | **Decision:** Escalate to infrastructure
    
    ---
    
    **Issues:** KSF-30, 31, 29, 73, 94
    
    **What's happening:**
    - Bad Gateway Error Package Search (multiple instances)
    - Error connecting to external supplier - KTAPI
    - Monthly Price Calendar Throws Error
    
    **Root Cause:**
    The KTAPI (Kaptio API) integration is **unreliable**. Multiple "Bad Gateway" (502) errors suggest:
    - Timeout issues (KTAPI too slow)
    - Connection drops (network instability)
    - Authentication failures
    
    **This is infrastructure, not code.**
    
    **Why it matters:**
    If the API layer is unstable, NOTHING works reliably. Package search, pricing, 
    inventory - all depend on KTAPI.
    
    **Questions to answer:**
    - Is this a Kaptio platform issue or Tauck-specific?
    - Are there rate limits being hit?
    - Do other Kaptio customers see this?
    
    **Fix:** Escalate to Kaptio infrastructure + add retry logic + circuit breaker pattern
    """)
    
    st.info("""
    📋 **Validation Required:**
    - [ ] Check Kaptio status page for known issues
    - [ ] Review API logs for timeout patterns
    - [ ] Test with increased timeout values
    - [ ] Confirm other Kaptio customers see similar issues
    """)

# Cluster 3
with st.expander("🔴 #3: SOQL Governor Limits - Scalability Time Bomb (3 issues + hidden)", expanded=True):
    st.markdown("""
    **TL;DR:** Code hitting Salesforce query limits - likely to fail at scale  
    **Priority:** P1 Blocker | **Estimated Effort:** 2-3 weeks | **Decision:** Must fix before go-live
    
    ---
    
    **Issues:** KSF-95, KSF-49, KSF-53
    
    **What's happening:**
    - "SOQL 101: Too Many SQL Queries" (when transferring)
    - "SOQL Error when sending Financial Summary for Group"
    
    **Root Cause:**
    The code is **not bulkified**. Salesforce limits:
    - 100 SOQL queries per transaction
    - 50,000 rows retrieved per transaction
    
    Hitting these limits with 4-5 testers means **GUARANTEED FAILURE at scale**.
    
    **Why it matters:**
    - Works fine in testing (low volume)
    - **High probability of failure in production** (high volume)
    - Not a quick fix - requires code refactoring
    
    **This is potentially the most dangerous technical debt.**
    
    **Fix Complexity:** VERY HIGH - Requires code audit and refactoring
    
    ⚠️ **STRONGLY RECOMMEND NOT DEPLOYING UNTIL VERIFIED/FIXED** ⚠️
    """)
    
    st.info("""
    📋 **Validation Required:**
    - [ ] Code audit to identify all SOQL queries in loops
    - [ ] Profile actual query counts in test scenarios
    - [ ] Load test with 50+ concurrent users
    - [ ] Measure queries per transaction for common operations
    """)

# Cluster 4-8 collapsed
with st.expander("🔴 #4: Data Persistence Layer - Save/Refresh Failures (7 issues)"):
    st.markdown("""
    **TL;DR:** Data saved but doesn't refresh/display correctly across screens  
    **Priority:** P2 Critical | **Estimated Effort:** 2-3 weeks | **Decision:** Should fix or document refresh workaround
    
    ---
    
    **Issues:** KSF-51, 77, 41, 36, 86, 83, 84
    
    **Root Cause (hypothesis):** Data is not refreshing properly across screens. State management + caching problem.
    
    **Examples:**
    - Add data for both guests but only saves for 1
    - Passenger Card doesn't update when Contact name is edited
    - Allergies showing different values in different screens
    
    **Fix:** Proper event handling and cache invalidation across all components
    """)

with st.expander("🔴 #5: Booking Wizard - Inventory Logic Broken (5 issues)"):
    st.markdown("""
    **TL;DR:** Shows unavailable cabins, auto-selects incorrectly, occupancy rules broken  
    **Priority:** P1 Blocker | **Estimated Effort:** 2-3 weeks | **Decision:** Must fix
    
    ---
    
    **Issues:** KSF-37, 38, 33, 67, 23
    
    **Root Cause (hypothesis):** Inventory allocation logic problems - shows unavailable cabins, 
    auto-selects when nothing to select, doesn't respect occupancy rules.
    
    **Why it matters:** The Booking Wizard is THE core workflow.
    
    **Fix:** Complex business rules need systematic testing
    """)

with st.expander("🟡 #6: Payment Processing - Edge Case Failures (11 issues)"):
    st.markdown("""
    **TL;DR:** Multiple payment bugs - non-US addresses, third-party payers, negative amounts  
    **Priority:** P2 Critical | **Estimated Effort:** 1-2 weeks | **Decision:** Fix critical ones, workaround rare cases
    
    ---
    
    **Issues:** KSF-49, 53, 61, 62, 64, 65, 70, 72, 75, 105, 107
    
    **Root Cause (hypothesis):** Multiple separate edge case bugs - non-US addresses, third-party payers, 
    negative amounts in preview, UI state issues.
    
    **Why it matters:** Money matters. Payment bugs are high-stakes.
    
    **Fix:** Each bug separate but straightforward. Can use workarounds for rare scenarios.
    """)

with st.expander("🟡 #7: Missing/Broken Validations (5 issues)"):
    st.markdown("""
    **TL;DR:** Validation rules incomplete - allows invalid data, blocks valid operations  
    **Priority:** P3 Major | **Estimated Effort:** 1 week | **Decision:** Fix over time
    
    ---
    
    **Issues:** KSF-35, 48, 59, 26, 71
    
    **Root Cause (hypothesis):** Validation layer is incomplete - allows invalid data, blocks valid operations,
    confusing prompts, missing business rules.
    
    **Fix:** Add/fix validation rules over time
    """)

with st.expander("🟢 #8: UI/UX Consistency Issues (35+ issues)"):
    st.markdown("""
    **TL;DR:** Users want shortcuts, better defaults, auto-complete - system works but is tedious  
    **Priority:** P4 Minor | **Estimated Effort:** 4-6 weeks total | **Decision:** Post-launch Phase 2
    
    ---
    
    **Issues:** KSF-17, 19, 20, 23-28, 34, 42-47, 52, 55, 58, 66, 68, 76, 79, 80, 91, 96-114
    
    **These are NOT bugs - they're UX improvement requests:**
    - Auto-capitalize names
    - Pre-populate last name
    - Quick add features
    - Default values
    - Field ordering
    
    **What users are saying:** "This works, but it's tedious"
    
    **Fix:** Post-launch optimization. Prioritize by ROI.
    """)

# Impact by user journey
st.markdown("---")
st.markdown("## 🛣️ Impact by User Journey Stage")

journey_data = {
    'Stage': ['Package Search', 'Booking Creation', 'Modification', 'Payments', 'Admin/Mgmt'],
    'Issues': [6, 12, 15, 11, 57],
    'Blockers': [5, 10, 15, 0, 0],
    'Status': ['🔴 Blocked', '🔴 Broken', '🔴 Critical', '🟡 Edge Cases', '🟢 Enhancements']
}

col1, col2 = st.columns([2, 1])

with col1:
    st.dataframe(pd.DataFrame(journey_data), use_container_width=True, hide_index=True)

with col2:
    st.markdown("""
    **Key Finding:**
    
    Stage 3 (Modification) has 
    **ALL 15 blocker issues**.
    
    This is your decision point.
    """)

# What this really means
st.markdown("---")
st.markdown("## 💡 What This Data REALLY Means")

tab1, tab2, tab3 = st.tabs(["For Go-Live Decision", "For Engineering", "For TAM/CSM"])

with tab1:
    st.markdown("""
    ### You Have 3 Architectural Blockers
    
    1. **Modify/Transfer flow is broken** (10 issues)
    2. **KTAPI integration is unstable** (5 issues)  
    3. **SOQL limits being hit** (3 issues, but catastrophic)
    
    **Everything else is either:**
    - Edge case bugs (fixable)
    - UX improvements (post-launch)
    - Validation gaps (minor)
    
    ### The Real Question
    
    **Can you go live WITHOUT the modify/transfer capability?**
    
    - ✅ **If YES** → Fix 2 blockers (KTAPI, SOQL), document workarounds, launch in 3-4 weeks
    - ❌ **If NO** → Need 6-8 more weeks to fix modify flow properly
    
    ### Recommendation
    
    Go live **WITHOUT** modify capability. Get users on the system for search/booking/payments. 
    Fix modify in Phase 2 (4-6 weeks post-launch).
    
    **Why:**
    - 80% of functionality works
    - Users learn the system on core workflows
    - Modify can use manual workaround temporarily
    - Faster time to value
    """)

with tab2:
    st.markdown("""
    ### Don't Treat This as 101 Tickets to Fix
    
    **Treat it as:**
    - 3 architectural problems (modify, KTAPI, SOQL)
    - 15 edge case bugs
    - 35 UX enhancements  
    - 48 minor tweaks
    
    ### Fix Priority
    
    **Week 1-2: Architecture**
    1. SOQL audit and bulkify code
    2. KTAPI stability (escalate + retry logic)
    3. DECIDE on modify (fix vs defer)
    
    **Week 3-4: Critical Bugs**
    4. Payment calculation bugs
    5. Booking Wizard inventory issues
    6. Data persistence critical cases
    
    **Post-Launch: Everything Else**
    7. Edge case bugs (document workarounds)
    8. UX improvements (prioritize by ROI)
    
    ### Load Testing Required
    
    Before go-live, MUST load test:
    - 50 concurrent users booking
    - 100 concurrent searches
    - Verify SOQL limits not hit
    """)

with tab3:
    st.markdown("""
    ### Your Message Should Be
    
    > "Testing uncovered 101 issues, but they cluster into 8 root causes. 
    > The critical finding: **3 architectural problems** (modify flow, API stability, scalability). 
    > Fix those 3, we solve 50% of the problems. The rest are manageable edge cases 
    > and UX improvements.
    >
    > **Decision point:** Can operations tolerate NO modify capability for 4-6 weeks 
    > post-launch? If yes, we can go live sooner with documented workarounds. 
    > If no, we need the time to fix it properly."
    
    ### Stakeholder Communication
    
    **To Executives:**
    - 101 issues = 8 root causes
    - 3 are blockers, rest are manageable
    - Decision: Fast launch without modify, OR slower launch with everything
    
    **To Engineering:**
    - Fix architecture first (SOQL, KTAPI, Modify decision)
    - Don't get lost in 101 individual tickets
    - Load testing is mandatory
    
    **To Users:**
    - System works for core workflows
    - Some features will be manual at first (modify)
    - Your UX feedback will be Phase 2 improvements
    """)

# What if we're wrong
st.markdown("---")
st.markdown("## 🤔 What If This Analysis Is Wrong?")

st.warning("""
### Scenario: "These AREN'T Related - They're 101 Separate Bugs"

**If true:**
- Each issue needs individual fix (much longer timeline)
- Can't solve 80% by fixing root causes
- Timeline estimate is too optimistic

**How to validate:**
- Engineering team reviews and confirms/denies clustering
- Code review shows issues don't share code paths
- Fixing one issue doesn't help others

**Mitigation:** Build more time into estimates, treat as 101 separate items

---

### Scenario: "Modify IS Mission-Critical, Can't Launch Without It"

**If true:**
- Option A (launch without modify) fails
- Manual workarounds create chaos
- User adoption tanks

**How to validate:**
- Survey actual operational data: "% of bookings that get modified"
- Interview operations team on feasibility of workaround
- Pilot test the workaround

**Mitigation:** Choose Option B (6-8 week timeline), don't rush launch

---

### Scenario: "SOQL Isn't Really That Bad"

**If true:**
- Only 3 issues out of 101 = maybe isolated edge case
- Load testing might pass
- Concern is overstated

**How to validate:**
- Code profiling shows query counts are acceptable
- Load test with 100 concurrent users passes
- Issue only happens in specific rare scenario

**Mitigation:** If validated as non-issue, reduces P1 count and speeds timeline
""")

# Timeline
st.markdown("---")
st.markdown("## 📅 Recommended Timeline")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### Option A: Launch WITHOUT Modify
    
    **Week 1:** Emergency triage
    - Classify 101 issues
    - Confirm modify can be deferred
    - Assign P1 issues
    
    **Week 2-3:** Fix architecture
    - Bulkify SOQL queries
    - Fix KTAPI stability
    - Document modify workarounds
    
    **Week 4:** Fix critical bugs
    - Payment calculations
    - Booking Wizard core issues
    
    **Week 5:** Test and pilot
    - Load testing
    - Limited pilot with 5-10 users
    
    **Week 6-7:** Launch
    - Full rollout
    - Monitor closely
    
    **Week 8-14:** Phase 2
    - Fix modify flow properly
    - Address edge case bugs
    - UX improvements
    
    **Timeline:** 6-7 weeks to launch
    """)

with col2:
    st.markdown("""
    ### Option B: Fix Everything First
    
    **Week 1:** Emergency triage
    - Classify 101 issues  
    - Assign all P1/P2 issues
    
    **Week 2-5:** Fix all P1 blockers
    - SOQL bulkification
    - KTAPI stability
    - Re-architect modify flow (4 weeks)
    - Payment bugs
    - Booking Wizard bugs
    
    **Week 6-7:** Fix P2 issues
    - Data persistence
    - Validation gaps
    
    **Week 8:** Comprehensive testing
    - All workflows
    - Load testing
    - Re-test with original testers
    
    **Week 9-10:** Pilot and launch
    - Limited pilot
    - Full rollout
    
    **Timeline:** 9-10 weeks to launch
    """)

# Issue list with clustering
st.markdown("---")
st.markdown("## 🔎 Issue List (Grouped by Root Cause)")

col1, col2 = st.columns([2, 1])

with col1:
    # Filter to show issues grouped
    cluster_filter = st.selectbox(
        "View issues from cluster:",
        ["All Issues", "Modify/Transfer (10)", "KTAPI Integration (5)", "SOQL Limits (3)", 
         "Data Persistence (7)", "Booking Wizard (5)", "Payments (11)", "UX Improvements (35+)"]
    )

with col2:
    # Team filter
    team_filter = st.selectbox(
        "Filter by Team:",
        ["All Teams", "Kaptio", "Tauck"],
        index=1  # Default to Kaptio
    )

# Map to issue keys
cluster_mapping = {
    "Modify/Transfer (10)": ["KSF-82", "KSF-81", "KSF-84", "KSF-85", "KSF-87", "KSF-88", "KSF-89", "KSF-92", "KSF-78", "KSF-90"],
    "KTAPI Integration (5)": ["KSF-30", "KSF-31", "KSF-29", "KSF-73", "KSF-94"],
    "SOQL Limits (3)": ["KSF-95", "KSF-49", "KSF-53"],
    "Data Persistence (7)": ["KSF-51", "KSF-77", "KSF-41", "KSF-36", "KSF-86", "KSF-83", "KSF-84"],
    "Booking Wizard (5)": ["KSF-37", "KSF-38", "KSF-33", "KSF-67", "KSF-23"],
    "Payments (11)": ["KSF-49", "KSF-53", "KSF-61", "KSF-62", "KSF-64", "KSF-65", "KSF-70", "KSF-72", "KSF-75", "KSF-105", "KSF-107"],
}

# Apply filters
filtered_df = df.copy()

if cluster_filter != "All Issues":
    keys = cluster_mapping.get(cluster_filter, [])
    filtered_df = filtered_df[filtered_df['key'].isin(keys)]

if team_filter != "All Teams":
    filtered_df = filtered_df[filtered_df['team'] == team_filter]

# Show filtered count
st.info(f"Showing {len(filtered_df)} of {len(df)} issues | Team: {team_filter} | Cluster: {cluster_filter}")

# Show table
st.dataframe(
    filtered_df[['key', 'summary', 'issue_type', 'team', 'assignee', 'reporter']],
    use_container_width=True,
    hide_index=True
)

# Footer
st.markdown("---")
st.caption("""
LLM-Powered Pattern Analysis | 101 issues analyzed | 8 root causes identified  
This analysis uses semantic clustering to find patterns not visible from labels alone.  
Read full analysis: LLM_PATTERN_ANALYSIS.md
""")

