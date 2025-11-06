"""
Tauck KSF User Testing Dashboard
Main entry point for Streamlit app
"""

import streamlit as st
import sys
from pathlib import Path

# Add utils to path
sys.path.append(str(Path(__file__).parent))

from utils.data_loader import load_ksf_issues, get_issue_statistics
from utils.metrics import calculate_deployment_health_score, get_health_status

# Page config
st.set_page_config(
    page_title="Tauck KSF User Testing Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .big-metric {
        font-size: 4rem;
        font-weight: bold;
        text-align: center;
    }
    .metric-label {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
    }
    .alert-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .alert-red {
        background-color: #ffe6e6;
        border-left: 4px solid #ff0000;
    }
    .alert-yellow {
        background-color: #fff9e6;
        border-left: 4px solid #ffcc00;
    }
    .alert-green {
        background-color: #e6ffe6;
        border-left: 4px solid: #00cc00;
    }
</style>
""", unsafe_allow_html=True)

# Load data (cached)
@st.cache_data
def load_data():
    try:
        df = load_ksf_issues()
        stats = get_issue_statistics(df)
        return df, stats
    except FileNotFoundError:
        st.error("❌ Could not find ksf_issues_export.json. Please ensure the data file exists.")
        return None, None
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        return None, None

# Main page
def main():
    st.title("📊 Tauck KSF User Testing Dashboard")
    st.markdown("### KAPI Salesforce Feedback - Initial Onsite Testing Analysis")
    
    # Load data
    df, stats = load_data()
    
    if df is None or stats is None:
        st.stop()
    
    # Calculate health score
    health_score = calculate_deployment_health_score(df)
    status_emoji, status_text = get_health_status(health_score)
    
    # Top-level metrics
    st.markdown("---")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Issues", stats['total_issues'])
    
    with col2:
        bug_pct = stats['bug_percentage']
        st.metric("Bugs", f"{stats['bug_count']} ({bug_pct:.1f}%)", 
                 delta=f"Target: <30%", delta_color="inverse")
    
    with col3:
        untriaged_pct = stats['untriaged_percentage']
        st.metric("Un-triaged", f"{stats['untriaged_count']} ({untriaged_pct:.0f}%)",
                 delta="🔴 Critical" if untriaged_pct > 90 else "")
    
    with col4:
        unassigned_pct = stats['unassigned_percentage']
        st.metric("Unassigned", f"{stats['unassigned_count']} ({unassigned_pct:.0f}%)",
                 delta="🔴 Critical" if unassigned_pct > 90 else "")
    
    with col5:
        st.metric("Deployment Health", f"{status_emoji} {health_score}/100",
                 delta=status_text)
    
    # Main content
    st.markdown("---")
    st.markdown("## 🎯 Quick Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Issue Type Distribution")
        st.markdown(f"""
        - **Bugs:** {stats['by_type'].get('Bug', 0)} ({stats['bug_percentage']:.1f}%) 🔴
        - **Improvements:** {stats['by_type'].get('Improvement', 0)} ({stats['by_type'].get('Improvement', 0)/stats['total_issues']*100:.1f}%)
        - **New Features:** {stats['by_type'].get('New Feature', 0)} ({stats['by_type'].get('New Feature', 0)/stats['total_issues']*100:.1f}%)
        - **Tasks:** {stats['by_type'].get('Task', 0)} ({stats['by_type'].get('Task', 0)/stats['total_issues']*100:.1f}%)
        """)
    
    with col2:
        st.markdown("### Top Reporters")
        for reporter, count in list(stats['by_reporter'].items())[:5]:
            pct = count / stats['total_issues'] * 100
            st.markdown(f"- **{reporter}:** {count} issues ({pct:.1f}%)")
    
    # Critical alerts
    st.markdown("---")
    st.markdown("## 🚨 Critical Alerts")
    
    if health_score < 50:
        st.markdown("""
        <div class="alert-box alert-red">
            <h3>🔴 NOT READY FOR DEPLOYMENT</h3>
            <p><strong>Critical Issues:</strong></p>
            <ul>
                <li>49.5% bug rate (target: <30%)</li>
                <li>100% of issues un-triaged</li>
                <li>97% of issues unassigned</li>
                <li>No visible remediation plan</li>
            </ul>
            <p><strong>Immediate Action Required:</strong> Emergency triage session within 48 hours</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown("---")
    st.markdown("## 📑 Dashboard Pages")
    
    st.info("""
    **Use the sidebar** to navigate to different dashboard views:
    
    1. **Executive Overview** - High-level deployment readiness
    2. **Issue Tracker** - Filterable list of all issues
    3. **Problem Areas** - Workflow and component analysis
    4. **Reporter Analysis** - Testing coverage by team
    5. **TAM/CSM Insights** - Strategic recommendations
    6. **Data Export** - Download data and reports
    """)
    
    # Footer
    st.markdown("---")
    st.caption(f"Dashboard data: {stats['total_issues']} issues from KSF project | Last updated: Nov 6, 2025")

if __name__ == "__main__":
    main()

