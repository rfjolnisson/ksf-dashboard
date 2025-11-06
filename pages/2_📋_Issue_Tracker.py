"""
Issue Tracker Page
Filterable and sortable view of all issues
"""

import streamlit as st
import sys
from pathlib import Path
import pandas as pd

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_ksf_issues

st.set_page_config(page_title="Issue Tracker", page_icon="📋", layout="wide")

# Load data
@st.cache_data
def load_data():
    return load_ksf_issues()

df = load_data()

# Header
st.title("📋 Issue Tracker")
st.markdown(f"### All {len(df)} Issues from User Testing")

# Filters in sidebar
st.sidebar.markdown("## 🔍 Filters")

# Issue Type filter
issue_types = ['All'] + sorted(df['issue_type'].unique().tolist())
selected_type = st.sidebar.selectbox("Issue Type", issue_types)

# Status filter
statuses = ['All'] + sorted(df['status'].unique().tolist())
selected_status = st.sidebar.selectbox("Status", statuses)

# Priority filter
priorities = ['All'] + sorted(df['priority'].unique().tolist())
selected_priority = st.sidebar.selectbox("Priority", priorities)

# Reporter filter
reporters = ['All'] + sorted(df['reporter'].unique().tolist())
selected_reporter = st.sidebar.selectbox("Reporter", reporters)

# Assignee filter
assignees = ['All'] + sorted(df['assignee'].unique().tolist())
selected_assignee = st.sidebar.selectbox("Assignee", assignees)

# Search
search_term = st.sidebar.text_input("🔎 Search in Summary", "")

# Apply filters
filtered_df = df.copy()

if selected_type != 'All':
    filtered_df = filtered_df[filtered_df['issue_type'] == selected_type]

if selected_status != 'All':
    filtered_df = filtered_df[filtered_df['status'] == selected_status]

if selected_priority != 'All':
    filtered_df = filtered_df[filtered_df['priority'] == selected_priority]

if selected_reporter != 'All':
    filtered_df = filtered_df[filtered_df['reporter'] == selected_reporter]

if selected_assignee != 'All':
    filtered_df = filtered_df[filtered_df['assignee'] == selected_assignee]

if search_term:
    filtered_df = filtered_df[filtered_df['summary'].str.contains(search_term, case=False, na=False)]

# Results count
st.info(f"📊 Showing {len(filtered_df)} of {len(df)} issues")

# Sort options
col1, col2, col3 = st.columns([2, 2, 6])

with col1:
    sort_by = st.selectbox("Sort by", ['key', 'issue_type', 'reporter', 'created'])

with col2:
    sort_order = st.selectbox("Order", ['Ascending', 'Descending'])

# Sort dataframe
ascending = (sort_order == 'Ascending')
filtered_df = filtered_df.sort_values(by=sort_by, ascending=ascending)

# Display options
show_description = st.checkbox("Show descriptions", value=False)

# Display issues
st.markdown("---")

for idx, row in filtered_df.iterrows():
    # Color code based on type
    if row['issue_type'] == 'Bug':
        bg_color = "#ffe6e6"
        icon = "🐛"
    elif row['issue_type'] == 'Improvement':
        bg_color = "#e6f7ff"
        icon = "⬆️"
    elif row['issue_type'] == 'New Feature':
        bg_color = "#f0f9e6"
        icon = "✨"
    else:
        bg_color = "#f9f9f9"
        icon = "✓"
    
    with st.expander(f"{icon} **[{row['key']}]** {row['summary']}", expanded=False):
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"**Type:** {row['issue_type']}")
            st.markdown(f"**Status:** {row['status']}")
        
        with col2:
            st.markdown(f"**Priority:** {row['priority']}")
            st.markdown(f"**Reporter:** {row['reporter']}")
        
        with col3:
            st.markdown(f"**Assignee:** {row['assignee']}")
            if row['created']:
                st.markdown(f"**Created:** {row['created'].strftime('%Y-%m-%d')}")
        
        with col4:
            if row['labels']:
                labels_str = ', '.join(row['labels']) if isinstance(row['labels'], list) else ''
                st.markdown(f"**Labels:** {labels_str}")
        
        if show_description and row['description']:
            st.markdown("**Description:**")
            st.markdown(row['description'][:500] + ("..." if len(row['description']) > 500 else ""))
        
        # Link to Jira
        st.markdown(f"[View in Jira →](https://tauckdev.atlassian.net/browse/{row['key']})")

# Export
st.markdown("---")
st.markdown("### 📥 Export Data")

col1, col2 = st.columns(2)

with col1:
    # Export filtered data as CSV
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="Download Filtered Issues (CSV)",
        data=csv,
        file_name=f"ksf_issues_filtered_{len(filtered_df)}.csv",
        mime="text/csv"
    )

with col2:
    # Export all data
    csv_all = df.to_csv(index=False)
    st.download_button(
        label="Download All Issues (CSV)",
        data=csv_all,
        file_name="ksf_issues_all.csv",
        mime="text/csv"
    )

st.caption(f"Issue Tracker | {len(df)} total issues | Filters applied: {len(filtered_df)} shown")

