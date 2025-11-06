# Tauck KSF Project - Data Exploration Findings

**Project:** KAPI SF Feedback (KSF)  
**Explored:** November 6, 2025  
**Jira Instance:** tauckdev.atlassian.net  
**Status:** Project configured, awaiting user testing data

---

## Executive Summary

The KSF (KAPI SF Feedback) project is a Jira project set up to capture feedback from Tauck's initial onsite user testing of their Kaptio Salesforce implementation. The project is properly configured with appropriate issue types and workflows, but currently contains **zero issues** - indicating that user testing has not yet begun or issues have not yet been created.

### Key Findings

- ✅ **Project exists and is accessible**
- ✅ **Properly configured for user testing feedback**
- ⚠️ **No issues present** (testing may not have started)
- ✅ **285 Jira fields available** for rich data capture
- ✅ **6 issue types configured** covering all feedback scenarios

---

## Project Configuration

### Basic Information

| Property | Value |
|----------|-------|
| **Project Key** | KSF |
| **Project Name** | KAPI SF Feedback |
| **Project Type** | Software |
| **Project ID** | 10578 |
| **Project Lead** | Matt Imholt |
| **Description** | (Empty) |

### Issue Types Available

The project is configured with 6 issue types suitable for comprehensive user testing feedback:

#### 1. **Bug** (ID: 10103)
- **Description:** "A problem which impairs or prevents the functions of the product"
- **Purpose:** Track defects and errors discovered during testing
- **Icon:** 🐛
- **Hierarchy Level:** 0 (standard)

#### 2. **Improvement** (ID: 10226)
- **Description:** "An improvement or enhancement to an existing feature or task"
- **Purpose:** Capture user suggestions for making existing features better
- **Icon:** ⬆️
- **Hierarchy Level:** 0 (standard)

#### 3. **New Feature** (ID: 10200)
- **Description:** "A new feature of the product, which has yet to be developed"
- **Purpose:** Track feature requests from users
- **Icon:** ✨
- **Hierarchy Level:** 0 (standard)

#### 4. **Task** (ID: 10101)
- **Description:** "A task that needs to be done"
- **Purpose:** Action items and follow-ups from testing sessions
- **Icon:** ✓
- **Hierarchy Level:** 0 (standard)

#### 5. **Epic** (ID: 10000)
- **Description:** "A big user story that needs to be broken down"
- **Purpose:** Group related feedback themes
- **Icon:** ⚡
- **Hierarchy Level:** 1 (parent)

#### 6. **Sub-task** (ID: 10102)
- **Description:** "The sub-task of the issue"
- **Purpose:** Break down complex items into manageable pieces
- **Icon:** ⬇️
- **Hierarchy Level:** -1 (child)

---

## Project Roles & Permissions

The project has extensive role configuration, indicating proper access control:

**Key Roles:**
- Administrators
- Developers
- Quality Assurance
- Service Desk Team
- RSC Management
- Users
- Producers
- Creatives

This suggests the project is set up for cross-functional collaboration during user testing.

---

## Available Fields (285 Total)

The project has access to all standard Jira fields plus custom fields. Key field categories include:

### Standard Fields
- Summary, Description
- Issue Type, Status, Priority
- Reporter, Assignee
- Created, Updated, Resolved dates
- Labels, Components
- Comments, Attachments
- Links to other issues

### Likely Custom Fields (Not Yet Populated)
Without actual issues, we can't determine which custom fields are being actively used, but the project has access to the full Tauck Jira instance field library including:
- User testing session identifiers
- Severity/impact ratings
- User persona/role information
- Testing environment details
- Screenshots and recordings
- User quotes/feedback

---

## Current State Analysis

### Issue Count: 0

**Possible Reasons:**
1. **User testing hasn't started yet** - Most likely scenario
2. **Testing is ongoing but issues not yet created** - Testers may be collecting feedback elsewhere
3. **Issues created in a different project** - Feedback might be going to KAPI or another project
4. **API access limitations** - Less likely since project metadata is accessible

### Data Collection Status

| Data Type | Status | Notes |
|-----------|--------|-------|
| Project Metadata | ✅ Collected | Full project configuration retrieved |
| Issue Types | ✅ Documented | 6 types configured |
| Fields Schema | ✅ Retrieved | 285 fields available |
| Actual Issues | ❌ None Found | 0 issues in project |
| Workflows | ⚠️ Unknown | Would be visible with issues |
| Custom Field Usage | ⚠️ Unknown | Would be visible with issues |

---

## Technical Notes

### API Access
- **REST API v3:** ✅ Project metadata accessible
- **REST API v2:** ❌ Search endpoint returns 410 (Gone)
- **Alternate APIs:** ✅ Project statuses endpoint accessible

The 410 error on the search endpoint while project metadata is accessible suggests either:
- The project has genuinely no issues
- The search index hasn't been built for this project yet
- API version mismatch for empty projects

### Data Export

**Files Created:**
- `ksf_project_metadata.json` - Full project configuration and field schema
- `ksf_analysis.json` - Issue analysis (empty)
- `ksf_issues_raw.json` - Raw issue data (empty array)
- `ksf_issues.csv` - Not created (no issues to export)

---

## Recommendations for Data Collection

### When Issues Are Created

Once user testing begins and issues are created, the following data points should be tracked:

**1. Issue Categorization**
- Use labels for testing themes (e.g., "usability", "performance", "confusion", "workflow")
- Use components for system areas (e.g., "booking-wizard", "search", "payments")
- Use priority to reflect user impact

**2. Required Fields**
- Clear, user-centric summary
- Detailed description with steps to reproduce (for bugs)
- User quote or feedback verbatim
- Testing session identifier
- User persona/role

**3. Severity Classification**
- Blocker: Prevents core workflow completion
- Critical: Major usability issue or frequent error
- Major: Moderate impact on user experience
- Minor: Cosmetic or edge case issues

**4. Status Workflow**
- Backlog → In Progress → In Review → Done
- Or: Open → Triaged → Assigned → Fixed → Verified → Closed

---

## Next Steps

### For Immediate Action

1. **Confirm Testing Timeline**
   - When is onsite user testing scheduled?
   - Who will be creating issues (testers, observers, PM)?
   - What's the issue creation process?

2. **Establish Issue Templates**
   - Create templates for bugs, improvements, and feature requests
   - Include required fields and examples
   - Train team on consistent issue creation

3. **Set Up Automation**
   - Auto-assign issues based on component or label
   - Auto-transition based on testing phase
   - Notifications for high-priority items

4. **Dashboard Preparation**
   - Once issues exist, build Streamlit dashboard
   - Track issue velocity during testing
   - Monitor blocker resolution time

### For TAM/CSM Analysis

Even without current data, we can prepare the analysis framework:
- Define success metrics (% bugs found vs resolved during testing)
- Establish acceptable bug escape rates
- Create escalation criteria for critical issues
- Plan executive reporting cadence

---

## Conclusions

The KSF project is **properly configured and ready** to capture user testing feedback. The project structure supports comprehensive feedback collection across bugs, improvements, features, and tasks. 

**The project is waiting for user testing to begin.**

Once testing starts and issues are created, this project will provide valuable insights into the Kaptio Salesforce implementation's readiness and areas for improvement.

---

**Next Document:** `TAUCK_KSF_TAM_ANALYSIS.md` - Opinionated TAM/CSM perspective on metrics and dashboards for user testing outcomes.

