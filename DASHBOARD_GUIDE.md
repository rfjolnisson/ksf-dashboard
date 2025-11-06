# Tauck KSF Dashboard - User Guide

## 🎯 Quick Start

### Launch the Dashboard

```bash
cd /Users/ragnarfjolnisson/Documents/2025\ Coding/tauck-ksf
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`

---

## 📊 Dashboard Pages

### 1. Home (app.py)
**Landing page with overview**
- Total issues: 101
- Deployment health score: 35/100 (🔴 Not Ready)
- Quick metrics: bugs, un-triaged, unassigned
- Navigation to all other pages

### 2. 📊 Executive Overview
**For: Executives, Stakeholders**

**What you'll see:**
- Large deployment health gauge (35/100)
- Critical stats cards
- Issue type distribution pie chart
- Top 5 red flags with details
- Go/No-Go traffic light (currently 🔴 RED)
- Workflow health status for each area
- Recommended next steps timeline

**Use this to:**
- Quickly assess deployment readiness
- Understand critical risks
- Make go/no-go decisions
- Communicate status to leadership

---

### 3. 📋 Issue Tracker
**For: Project Managers, Engineers**

**What you'll see:**
- Full list of all 101 issues
- Filters: Type, Status, Reporter, Assignee, Labels
- Search functionality
- Sortable table
- Expandable details with descriptions
- Direct links to Jira

**Use this to:**
- Find specific issues
- Filter by criteria (e.g., "all bugs from Amber")
- Export filtered results as CSV
- Track down issues by keyword

---

### 4. 🎯 Problem Areas
**For: Engineering Leads, TAMs**

**What you'll see:**
- Workflow health cards (Booking, Modify, Search, etc.)
- Issue distribution by label/theme
- Likely blocker issues identified
- Critical areas breakdown
- Prioritization recommendations

**Use this to:**
- Identify which workflows need attention
- Find clustering of issues
- Spot critical integration problems
- Plan remediation priorities

---

### 5. 👥 Reporter Analysis
**For: Test Leads, TAMs**

**What you'll see:**
- Issues by reporter bar chart
- Detailed tester profiles
- Issue type breakdown per tester
- Testing coverage assessment
- Timeline analysis (when available)

**Use this to:**
- Understand testing coverage
- Identify gaps in testing
- Recognize top contributors
- Plan re-testing strategy

---

### 6. 🎯 TAM/CSM Insights
**For: TAMs, CSMs, Account Teams**

**What you'll see:**
- Triage urgency meters
- Timeline to deployment readiness (4-6 weeks)
- Success criteria checklist
- Recommended actions by day
- Stakeholder communication templates
- Risk assessment

**Use this to:**
- Plan remediation timeline
- Communicate with stakeholders
- Track progress against success criteria
- Generate executive updates

---

### 7. 📥 Data Export
**For: Everyone**

**What you'll see:**
- CSV export options (all, bugs, improvements, custom)
- JSON export for statistics and raw data
- Executive summary generator
- Custom filter builder
- Data preview options

**Use this to:**
- Download data for offline analysis
- Share with stakeholders
- Create custom reports
- Integrate with other tools

---

## 💡 Common Use Cases

### Use Case 1: Executive Briefing
1. Open **Executive Overview**
2. Screenshot the health score and top 5 red flags
3. Go to **TAM/CSM Insights**
4. Copy the executive message template
5. Go to **Data Export**
6. Download Executive Summary

### Use Case 2: Triage Planning
1. Open **Problem Areas**
2. Review workflow health and likely blockers
3. Go to **Issue Tracker**
4. Filter to bugs only
5. Export CSV of all bugs
6. Use as input for triage session

### Use Case 3: Testing Coverage Review
1. Open **Reporter Analysis**
2. Review tester contributions
3. Check testing coverage assessment
4. Identify gaps
5. Plan additional testing

### Use Case 4: Progress Tracking
1. Re-run data fetch: `python3 explore_ksf_data.py`
2. Refresh dashboard (Streamlit auto-reloads)
3. Check **Executive Overview** for updated health score
4. Review **TAM/CSM Insights** success criteria
5. Track % of issues resolved

---

## 📈 Key Metrics Explained

### Deployment Health Score (0-100)
Calculated based on:
- **Bug percentage** (lower is better) - 49.5% = -30 points
- **Triage status** (triaged is better) - 100% untriaged = -40 points
- **Assignment status** (assigned is better) - 97% unassigned = -20 points
- **Priority distribution** (having priorities is better) - All undefined = -10 points

**Current Score: 35/100 🔴 Not Ready**

**Thresholds:**
- 90-100: 🟢 Ready
- 75-89: 🟡 Caution
- 50-74: 🟠 At Risk
- 0-49: 🔴 Not Ready

### Bug Percentage
**Current: 49.5%**  
**Target: <30%**

High bug rate indicates system immaturity. Production-ready systems should have:
- Bugs: <30%
- Improvements: 30-40%
- Features: 10-20%
- Tasks: 10-20%

### Triage Status
**Current: 0% triaged**  
**Target: 100% triaged**

All issues should have:
- Priority assigned (P1-P4)
- Owner assigned
- Target resolution date

### Workflow Health
Color-coded by issue count:
- 🟢 Green (0 issues): Good
- 🟡 Yellow (1-2 issues): Minor
- 🟠 Orange (3-5 issues): Moderate
- 🔴 Red (6+ issues): Critical

---

## 🔄 Refreshing Data

### When Issues Change in Jira
1. Re-run the fetch script:
   ```bash
   python3 explore_ksf_data.py
   ```
2. Streamlit will automatically detect file changes and prompt to rerun
3. Click "Rerun" or just refresh your browser

### If Using Browser Export
1. Run browser console script again
2. Save new `ksf_issues_export.json`
3. Move to project directory
4. Run analysis:
   ```bash
   python3 analyze_exported_data.py ksf_issues_export.json
   ```
5. Refresh dashboard

---

## 🐛 Troubleshooting

### Dashboard Won't Load
- Check you're in the right directory
- Ensure `ksf_issues_export.json` exists
- Try: `streamlit run app.py --server.port 8502` (different port)

### Data Not Showing
- Verify `ksf_issues_export.json` has data
- Check file permissions
- Look for error messages in terminal

### Charts Not Displaying
- Update plotly: `pip install --upgrade plotly`
- Update streamlit: `pip install --upgrade streamlit`
- Clear cache: Click "C" in dashboard, then "Clear cache"

### Performance Slow
- Streamlit caches data automatically
- If slow, check file sizes
- 101 issues should load quickly

---

## 📁 File Structure

```
tauck-ksf/
├── app.py                          # Main dashboard entry
├── utils/
│   ├── data_loader.py             # Load and parse JSON
│   ├── metrics.py                 # Calculate health scores
│   └── visualizations.py          # Chart functions
├── pages/
│   ├── 1_📊_Executive_Overview.py
│   ├── 2_📋_Issue_Tracker.py
│   ├── 3_🎯_Problem_Areas.py
│   ├── 4_👥_Reporter_Analysis.py
│   ├── 5_🎯_TAM_Insights.py
│   └── 6_📥_Data_Export.py
├── ksf_issues_export.json         # Data source (101 issues)
├── ksf_issues.csv                 # Tabular format
├── ksf_analysis.json              # Statistics
└── TAUCK_KSF_ACTUAL_FINDINGS_TAM_ANALYSIS.md  # Full analysis
```

---

## 🎨 Customization

### Change Colors
Edit the RGB values in page files:
- Red (critical): `#ffe6e6`, `#cc0000`
- Yellow (warning): `#fff9e6`, `#cc9900`
- Green (good): `#e6ffe6`, `#00cc00`

### Add New Metrics
1. Add calculation in `utils/metrics.py`
2. Display in relevant page
3. Update documentation

### Modify Health Score Logic
Edit `calculate_deployment_health_score()` in `utils/metrics.py`

---

## 📞 Support

For questions or issues:
- Review `TAUCK_KSF_ACTUAL_FINDINGS_TAM_ANALYSIS.md` for detailed TAM insights
- Check `README.md` for project overview
- Review `DATA_EXPLORATION_FINDINGS.md` for technical details

---

**Dashboard created:** November 6, 2025  
**Data source:** 101 issues from KSF project  
**Purpose:** TAM/CSM analysis and deployment readiness assessment

