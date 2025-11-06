# How to Export KSF Issues Data

## Problem
The API token has permission to view project metadata but **not individual issues**. You can see 97 issues in the web UI at:
https://tauckdev.atlassian.net/jira/software/c/projects/KSF/issues

But API calls return 0 issues or 404 errors.

## Solution Options

### Option 1: Export from Jira Web UI (Easiest)

1. Go to: https://tauckdev.atlassian.net/jira/software/c/projects/KSF/issues?jql=project%20%3D%20%22KSF%22%20ORDER%20BY%20created%20DESC

2. Click the **"⋮" (three dots)** menu in the top right

3. Select **"Export"** → **"Export Excel (All Fields)"** or **"CSV (Current Fields)"**

4. Save the file to the `tauck-ksf` directory

5. Run the conversion script:
```bash
cd /Users/ragnarfjolnisson/Documents/2025\ Coding/tauck-ksf
python3 convert_exported_data.py ksf_export.csv
```

---

### Option 2: Browser Console Script (Get Full JSON)

1. Go to: https://tauckdev.atlassian.net/jira/software/c/projects/KSF/issues?jql=project%20%3D%20%22KSF%22%20ORDER%20BY%20created%20DESC

2. Open Browser Developer Tools (F12 or Cmd+Option+I)

3. Go to the **Console** tab

4. Paste and run this script:

```javascript
// Fetch all KSF issues using browser session
async function exportKSFIssues() {
    const baseUrl = 'https://tauckdev.atlassian.net';
    const jql = 'project=KSF ORDER BY created DESC';
    let allIssues = [];
    let startAt = 0;
    const maxResults = 100;
    
    console.log('Starting export...');
    
    while (true) {
        const url = `${baseUrl}/rest/api/3/search?jql=${encodeURIComponent(jql)}&startAt=${startAt}&maxResults=${maxResults}`;
        
        try {
            const response = await fetch(url, {
                credentials: 'include',
                headers: {
                    'Accept': 'application/json'
                }
            });
            
            if (!response.ok) {
                console.error('Error:', response.status, response.statusText);
                break;
            }
            
            const data = await response.json();
            const issues = data.issues || [];
            allIssues = allIssues.concat(issues);
            
            console.log(`Fetched ${allIssues.length} of ${data.total} issues...`);
            
            if (startAt + maxResults >= data.total) {
                break;
            }
            
            startAt += maxResults;
            
            // Small delay to be nice to the API
            await new Promise(resolve => setTimeout(resolve, 500));
            
        } catch (error) {
            console.error('Fetch error:', error);
            break;
        }
    }
    
    console.log(`✅ Export complete: ${allIssues.length} issues`);
    
    // Download as JSON
    const dataStr = JSON.stringify({
        total: allIssues.length,
        exportedAt: new Date().toISOString(),
        jql: jql,
        issues: allIssues
    }, null, 2);
    
    const dataBlob = new Blob([dataStr], {type: 'application/json'});
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'ksf_issues_export.json';
    link.click();
    
    console.log('✅ Download started: ksf_issues_export.json');
    
    return allIssues;
}

// Run the export
exportKSFIssues();
```

5. This will download `ksf_issues_export.json` to your Downloads folder

6. Move it to the tauck-ksf directory:
```bash
mv ~/Downloads/ksf_issues_export.json /Users/ragnarfjolnisson/Documents/2025\ Coding/tauck-ksf/
```

7. Process it with the analysis script:
```bash
cd /Users/ragnarfjolnisson/Documents/2025\ Coding/tauck-ksf
python3 analyze_exported_data.py ksf_issues_export.json
```

---

### Option 3: Fix API Token Permissions (Requires Admin)

1. Log into Jira as administrator

2. Go to **Project Settings** → **Permissions**

3. Ensure the API token user (`mimholt@tauck.com`) has these permissions:
   - **Browse Projects**
   - **View Development Tools** (might be needed)
   - Proper role assignment

4. Alternatively, create a new API token with full permissions:
   - Go to: https://id.atlassian.com/manage-profile/security/api-tokens
   - Create new token
   - Update `.env` file with new token

---

## Recommended Approach

**Use Option 2 (Browser Console Script)** because:
- ✅ Gets full JSON data with all fields
- ✅ Uses your existing web session (you can already see the issues)
- ✅ No permission issues
- ✅ Can be automated easily
- ✅ Provides data in the same format our analysis tools expect

---

## After Export

Once you have the data file, I'll update the analysis scripts to:
1. Process all 97 issues
2. Generate comprehensive statistics
3. Create the TAM/CSM dashboard
4. Provide actionable insights on the user testing findings

