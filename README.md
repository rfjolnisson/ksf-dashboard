# Tauck KSF - Jira Data Analysis & User Testing Insights

Analysis framework for Tauck's KSF project (**KAPI SF Feedback** - initial onsite user testing of Kaptio Salesforce implementation).

## Current Status

✅ **Project Configured and Ready**  
⚠️ **No Issues Yet** - User testing has not begun or issues not yet created  
📊 **Analysis Framework Complete** - Ready to analyze data when available

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Credentials Already Configured
The `.env` file contains credentials for `tauckdev.atlassian.net` KSF project access.

### 3. Fetch Latest Data
```bash
python explore_ksf_data.py
```

This script will:
- Connect to Jira and fetch KSF project metadata
- Retrieve all issues (currently 0 issues)
- Export raw JSON data and CSV for analysis
- Update analysis files automatically

### 4. Review Documentation
- **DATA_EXPLORATION_FINDINGS.md** - Technical analysis of project structure and current state
- **TAUCK_KSF_TAM_ANALYSIS.md** - Opinionated TAM/CSM strategic framework for user testing metrics

## Project Files

| File | Purpose | Status |
|------|---------|--------|
| `explore_ksf_data.py` | Data fetching script | ✅ Complete |
| `ksf_project_metadata.json` | Project configuration and fields | ✅ Generated |
| `ksf_issues_raw.json` | Raw issue data | ⚠️ Empty (no issues yet) |
| `ksf_analysis.json` | Issue analysis | ⚠️ Empty (no issues yet) |
| `ksf_issues.csv` | Tabular data | ⚠️ Not created (no issues) |
| `DATA_EXPLORATION_FINDINGS.md` | Technical findings | ✅ Complete |
| `TAUCK_KSF_TAM_ANALYSIS.md` | TAM/CSM strategy | ✅ Complete |

## Project Context

**KSF** = KAPI SF Feedback  
**KAPI** = Kaptio (travel booking platform)  
**SF** = Salesforce implementation at Tauck

### Purpose
This project tracks feedback from Tauck's initial onsite user testing of their new Kaptio Salesforce booking system. The goal is to:
- Capture bugs and issues discovered during testing
- Collect user experience feedback and improvement suggestions
- Track resolution of critical items before go-live
- Assess deployment readiness
- Build user confidence in the new system

### Issue Types Configured
- **Bug** - Defects and errors found during testing
- **Improvement** - Enhancement suggestions for existing features
- **New Feature** - Feature requests from users
- **Task** - Action items and follow-ups
- **Epic** - Grouped feedback themes
- **Sub-task** - Breakdown of complex items

## ✅ Dashboard Now Available!

**101 real user testing issues** have been retrieved and analyzed. The interactive Streamlit dashboard is ready!

### Launch the Dashboard

**🎯 NEW: LLM-Powered Insights Dashboard (RECOMMENDED)**
```bash
cd /Users/ragnarfjolnisson/Documents/2025\ Coding/tauck-ksf
streamlit run insights_app.py
```

**Single-page dashboard focused on MEANING:**
- **Executive Summary:** Understand in 30 seconds
- **8 Root Cause Clusters:** Not 101 separate problems
- **Cluster Visualization:** Bubble chart by size and priority
- **What If We're Wrong:** Alternative scenarios
- **Validation Checklists:** How to verify the analysis
- **Go-Live Decision Framework:** Fix or defer modify capability?

**Features:**
- TL;DR for every cluster
- Effort estimates (weeks)
- Hypothesis validation steps
- Honest uncertainty acknowledgment
- Actionable recommendations

**📊 Original Multi-Page Dashboard**
```bash
streamlit run app.py
```

Six detailed pages with filters, exports, and comprehensive views.

The dashboard provides:

1. **📊 Executive Overview** - Deployment readiness at a glance
   - Health score: 35/100 (🔴 Not Ready)
   - Critical statistics and red flags
   - Go/No-Go assessment

2. **📋 Issue Tracker** - Filter and search all 101 issues
   - Sort by type, reporter, status
   - Export filtered results
   - Direct links to Jira

3. **🎯 Problem Areas** - Workflow and component analysis
   - Booking Wizard: 6 issues 🔴
   - KTAPI Integration: 5 issues 🔴
   - Modify/Transfer: 7 issues 🔴
   - Likely blocker identification

4. **👥 Reporter Analysis** - Testing coverage insights
   - Amber Halliday: 51 issues (primary tester)
   - Testing thoroughness by team member
   - Coverage gap analysis

5. **🎯 TAM/CSM Insights** - Strategic recommendations
   - 4-6 week delay recommended
   - Triage urgency assessment
   - Stakeholder communication templates

6. **📥 Data Export** - Download reports and data
   - CSV exports (all, bugs only, custom filters)
   - JSON statistics
   - Executive summary document

## TAM/CSM Framework

The `TAUCK_KSF_TAM_ANALYSIS.md` document provides strategic guidance on:

### Metrics That Matter
- Blocker resolution velocity
- User sentiment index
- Critical workflow completion rate
- Issue severity distribution
- Testing coverage completeness

### Dashboard Recommendations
- Executive dashboard design
- Operational dashboard for TAM team
- Real-time testing session tracking

### Red Flags & Success Indicators
- When to escalate (stop testing criteria)
- When you're ready for go-live
- How to communicate with stakeholders

### Visualization Recommendations
- Burndown charts, sentiment heatmaps, word clouds
- Component analysis, user journey maps

## Next Steps

### Immediate
1. ✅ Project structure configured
2. ✅ Data exploration framework ready
3. ✅ TAM/CSM analysis complete
4. ⏸️ **Waiting for user testing to begin**

### When Testing Starts
1. Run `explore_ksf_data.py` daily to fetch new issues
2. Monitor issue trends using the CSV exports
3. Build Streamlit dashboard based on actual data patterns
4. Apply TAM/CSM framework for stakeholder communication

### For Long-term Success
1. Establish issue creation standards (use templates)
2. Set up automation for high-priority items
3. Create executive reporting cadence
4. Plan post-launch monitoring

## Support

**Project Lead:** Matt Imholt  
**Jira Instance:** https://tauckdev.atlassian.net  
**Project Key:** KSF  
**Project Name:** KAPI SF Feedback  

For questions or issues with this analysis framework, refer to the comprehensive documentation in the markdown files.

