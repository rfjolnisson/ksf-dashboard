"""
Reporter & Tester Analysis Page
Understand testing coverage and team contributions
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_ksf_issues, get_issue_statistics
from utils.visualizations import create_reporter_chart, create_bar_chart

st.set_page_config(page_title="Reporter Analysis", page_icon="👥", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = load_ksf_issues()
    stats = get_issue_statistics(df)
    return df, stats

df, stats = load_data()

# Header
st.title("👥 Reporter & Tester Analysis")
st.markdown("### Testing Coverage and Team Contributions")

# Reporter Overview
st.markdown("## 📊 Issues by Reporter")

col1, col2 = st.columns([3, 2])

with col1:
    st.plotly_chart(create_reporter_chart(stats['by_reporter']), use_container_width=True)

with col2:
    st.markdown("### Tester Statistics")
    
    total_issues = stats['total_issues']
    
    for reporter, count in sorted(stats['by_reporter'].items(), key=lambda x: x[1], reverse=True):
        pct = count / total_issues * 100
        
        st.markdown(f"""
        **{reporter}**
        - {count} issues ({pct:.1f}%)
        - {'🌟 Primary Tester' if count > 40 else '⭐ Active' if count > 15 else ''}
        """)

# Detailed Reporter Analysis
st.markdown("---")
st.markdown("## 🔍 Detailed Tester Profiles")

reporters = sorted(stats['by_reporter'].items(), key=lambda x: x[1], reverse=True)

for reporter, total_count in reporters:
    if total_count > 0:
        reporter_df = df[df['reporter'] == reporter]
        
        with st.expander(f"**{reporter}** - {total_count} issues", expanded=(total_count > 40)):
            col1, col2, col3 = st.columns(3)
            
            # Issue type breakdown
            with col1:
                st.markdown("### Issue Types")
                type_counts = reporter_df['issue_type'].value_counts()
                for issue_type, count in type_counts.items():
                    pct = count / total_count * 100
                    st.markdown(f"- **{issue_type}:** {count} ({pct:.0f}%)")
            
            # Labels used
            with col2:
                st.markdown("### Top Labels")
                all_labels = []
                for labels in reporter_df['labels']:
                    if isinstance(labels, list):
                        all_labels.extend(labels)
                
                from collections import Counter
                label_counts = Counter(all_labels)
                
                if label_counts:
                    for label, count in label_counts.most_common(5):
                        st.markdown(f"- **{label}:** {count}")
                else:
                    st.markdown("_No labels used_")
            
            # Testing focus areas
            with col3:
                st.markdown("### Focus Areas")
                
                # Analyze what they tested based on summary keywords
                summaries = ' '.join(reporter_df['summary'].tolist()).lower()
                
                workflows = {
                    'Booking': ['booking', 'book', 'wizard'],
                    'Modify': ['modify', 'transfer', 'change'],
                    'Payments': ['payment', 'pay', 'voucher'],
                    'Search': ['search', 'package'],
                    'Contacts': ['contact', 'household', 'passenger']
                }
                
                for workflow, keywords in workflows.items():
                    if any(kw in summaries for kw in keywords):
                        st.markdown(f"✓ {workflow}")
            
            # Sample issues
            st.markdown("### Sample Issues")
            for idx, row in reporter_df.head(3).iterrows():
                st.markdown(f"- [{row['key']}] {row['summary'][:80]}...")

# Testing Coverage Analysis
st.markdown("---")
st.markdown("## 📋 Testing Coverage Assessment")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ✅ Strengths")
    st.success("""
    - **Active Participation:** 4 different testers contributed
    - **Thorough Testing:** Amber found 51 issues - very detailed
    - **Multiple Perspectives:** Different testers bring different viewpoints
    - **Good Bug Detection:** 50 bugs found shows thorough testing
    """)
    
    st.markdown("### 📊 Coverage by Workflow")
    
    workflows_tested = {}
    for workflow, keywords in {
        'Booking Wizard': 6,
        'Modify/Transfer': 7,
        'Payments': 'Multiple',
        'Contacts': 'Multiple',
        'Search': 'Multiple',
        'Reports': 'Minimal'
    }.items():
        status = "✅" if isinstance(keywords, int) and keywords > 0 or keywords == 'Multiple' else "⚠️"
        st.markdown(f"{status} **{workflow}:** {keywords} issues")

with col2:
    st.markdown("### ⚠️ Potential Gaps")
    st.warning("""
    - **Uneven Distribution:** Amber found 51% of all issues
    - **Michelle's Coverage:** Only 5 issues - did she test less?
    - **Priority Setting:** None set - suggests no triage collaboration
    - **Assignment Gap:** 97% unassigned - testers not involved in resolution?
    """)
    
    st.markdown("### 🤔 Questions to Answer")
    st.info("""
    1. Did each tester focus on specific workflows?
    2. Was testing time limited for some participants?
    3. Are there untested scenarios or edge cases?
    4. Did all user personas participate?
    """)

# Issue Quality Analysis
st.markdown("---")
st.markdown("## ⭐ Issue Quality & Detail")

st.markdown("""
**Issue Quality Indicators:**
- All issues have clear summaries ✅
- Issues include labels for categorization ✅
- Descriptions provide context ✅
- Issues are actionable ✅

**Observation:** The quality of reported issues is high - testers documented problems clearly 
and provided enough detail for developers to understand and reproduce.
""")

# Timeline Analysis (if dates available)
st.markdown("---")
st.markdown("## 📅 Testing Timeline")

if 'created' in df.columns and df['created'].notna().any():
    # Group by date
    df['date'] = pd.to_datetime(df['created']).dt.date
    issues_by_date = df.groupby('date').size().reset_index(name='count')
    
    st.line_chart(issues_by_date.set_index('date'))
    
    st.markdown(f"""
    - **Testing Period:** {df['date'].min()} to {df['date'].max()}
    - **Peak Day:** {issues_by_date.loc[issues_by_date['count'].idxmax(), 'date']} ({issues_by_date['count'].max()} issues)
    - **Total Days:** {(df['date'].max() - df['date'].min()).days} days
    """)
else:
    st.info("Date information not available for timeline analysis")

# Recommendations
st.markdown("---")
st.markdown("## 💡 Recommendations")

st.markdown("""
### For Future Testing Sessions

1. **Balance Testing Load**
   - Ensure each tester has similar time allocation
   - Michelle found only 5 issues - was this by design or constraint?

2. **Document Coverage**
   - Create a testing matrix: tester vs. workflow
   - Identify any untested areas
   - Ensure all user personas represented

3. **Involve Testers in Triage**
   - Testers should help prioritize issues they found
   - They know the business impact best
   - Current state: 0% tester involvement in priority setting

4. **Testing Debrief**
   - Interview each tester:
     - What worked well?
     - What was confusing?
     - What wasn't tested?
   - Capture insights beyond the issues logged

5. **Recognition**
   - Amber found 51 issues - excellent work! 🌟
   - Thank all participants for thorough testing
   - Share results and how feedback is being used
""")

st.caption("Reporter Analysis | Testing coverage and team contributions")

