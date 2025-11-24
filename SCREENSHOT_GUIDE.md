# 📸 SCREENSHOT CHECKLIST - VCS Unit 3 Assignment

## Important: Follow this guide to take all required screenshots!

---

## STEP 1: Create GitHub Repository (DO THIS FIRST!)

Before taking any screenshots, you need to:

1. **Go to GitHub.com** and create a new repository named `unit3-assignment`
2. **Make it public** (so GitHub Pages can work)
3. **DO NOT initialize with README** (we already have files)
4. **Copy the repository URL** (you'll need it)

5. **Push your local code to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR-USERNAME/unit3-assignment.git
   git branch -M main
   git push -u origin main
   ```

---

## 📸 SCREENSHOT 1: Git Log (Q6)
**Status: ✅ READY TO TAKE NOW**

**What to do:**
- Open PowerShell in your project folder
- Run: `git log --oneline`
- Take a screenshot showing all 3 commits

**What it shows:**
```
ffacbd4 ci: add GitHub Pages site and Actions workflows
f4a8e81 feat: implement project structure with calculator module
ef599d5 docs: add comprehensive project documentation
```

**Save as:** `git-log-screenshot.png` in the `assets/` folder

---

## 📸 SCREENSHOT 2: README on GitHub (Q1)
**Status: ⏳ AFTER you push to GitHub**

**What to do:**
1. Push your code to GitHub (see STEP 1)
2. Go to your repository homepage on GitHub
3. Scroll down to see the rendered README.md
4. Take a screenshot showing:
   - Headings (# and ##)
   - Lists (bullet points)
   - Code blocks (```bash```)
   - Hyperlinks (blue clickable links)

**Save as:** `readme-rendered-screenshot.png`

---

## 📸 SCREENSHOT 3: GitHub Wiki Page (Q2)
**Status: ⏳ AFTER you create Wiki**

**What to do:**
1. In your GitHub repository, click the **"Wiki"** tab
2. Click **"Create the first page"**
3. Title: **"Project Overview"**
4. Content (copy and paste):
   ```
   # Project Overview
   
   This repository demonstrates comprehensive GitHub features for the VCS Unit 3 Assignment.
   
   ## Purpose
   This project showcases documentation, collaboration tools, and automation workflows using GitHub.
   
   ## Key Features
   - Professional documentation with Markdown
   - Automated testing with GitHub Actions
   - Issue tracking and milestone management
   
   ## Navigation
   - [[Home|Home]]
   - [[Contributing Guidelines|Contributing]]
   - [[Code of Conduct|Code-of-Conduct]]
   ```
5. Click **"Save Page"**
6. Create another page called "Contributing" (link will work)
7. Take screenshot showing the Wiki page with links

**Save as:** `wiki-screenshot.png`

---

## 📸 SCREENSHOT 4: GitHub Pages Live Site (Q4)
**Status: ⏳ AFTER you enable GitHub Pages**

**What to do:**
1. In your GitHub repo, go to **Settings**
2. Scroll down to **"Pages"** in the left sidebar
3. Under "Source", select **"Deploy from a branch"**
4. Select branch: **main** and folder: **/ (root)**
5. Click **Save**
6. Wait 1-2 minutes
7. Visit the URL: `https://YOUR-USERNAME.github.io/unit3-assignment/`
8. Take screenshot of the live website

**Save as:** `github-pages-screenshot.png`

---

## 📸 SCREENSHOT 5: GitHub Actions - Hello Workflow (Q12)
**Status: ⏳ AFTER you push to GitHub**

**What to do:**
1. Push your code to GitHub (it will trigger the workflow automatically)
2. Go to the **"Actions"** tab in your repository
3. Click on the latest workflow run: **"Hello GitHub Actions"**
4. Wait for it to complete (green checkmark)
5. Click on the job **"hello"**
6. Take screenshot showing:
   - Green checkmark (success)
   - "Hello GitHub Actions" in the output
   - Timestamp and repository info

**Save as:** `hello-actions-screenshot.png`

---

## 📸 SCREENSHOT 6: GitHub Actions - Test Workflow Logs (Q13 & Q14)
**Status: ⏳ AFTER you push to GitHub**

**What to do:**
1. Go to **"Actions"** tab
2. Click on **"Run Tests and Check Code"** workflow
3. Click on a job (e.g., "test (3.11)")
4. Expand each step to see logs
5. Take screenshot showing:
   - Checkout code (✓)
   - Set up Python (✓)
   - Install dependencies (✓)
   - Run tests (✓)
   - Each step's output

**Save as:** `test-workflow-screenshot.png`

---

## 📸 SCREENSHOT 7: GitHub Issues (Q9)
**Status: ⏳ AFTER you create issues**

**What to do:**
1. Go to **"Issues"** tab in GitHub
2. Click **"New Issue"**
3. Create 3 issues:

   **Issue 1:**
   - Title: `[BUG] Division by zero not handled in calculator`
   - Body: `The calculator.divide() method should handle division by zero more gracefully.`
   - Label: `bug`
   
   **Issue 2:**
   - Title: `[FEATURE] Add square root operation to calculator`
   - Body: `Add a sqrt() method to the Calculator class for calculating square roots.`
   - Label: `enhancement`
   
   **Issue 3:**
   - Title: `[DOCS] Update README with usage examples`
   - Body: `Add practical examples of how to use the calculator module.`
   - Label: `documentation`

4. Take screenshot showing all 3 issues with their labels

**Save as:** `issues-screenshot.png`

---

## 📸 SCREENSHOT 8: Milestone Page (Q10)
**Status: ⏳ AFTER you create milestone**

**What to do:**
1. Go to **"Issues"** tab
2. Click **"Milestones"**
3. Click **"New Milestone"**
4. Title: **"Sprint 1"**
5. Due date: 1 week from today
6. Description: `First sprint - Focus on core functionality and documentation`
7. Click **"Create Milestone"**
8. Go back to issues and assign 2 issues to "Sprint 1"
9. Take screenshot showing milestone progress (e.g., "2 open, 0 closed")

**Save as:** `milestone-screenshot.png`

---

## 📸 SCREENSHOT 9: Issue Auto-Close with Commit (Q11)
**Status: ⏳ AFTER you create a commit that fixes an issue**

**What to do:**
1. Note the issue number (e.g., #1 for the bug issue)
2. Make a small change to fix it
3. Commit with message: `fix: handle division by zero properly Fixes #1`
4. Push to GitHub
5. Go to the issue page - it should automatically close
6. Take screenshot showing:
   - Issue status: **Closed**
   - Comment: "closed this in commit abc1234"
   - The commit message with "Fixes #1"

**Save as:** `issue-autoclose-screenshot.png`

---

## 📸 SCREENSHOT 10: Actions Tab Overview (Q5)
**Status: ⏳ AFTER workflows have run**

**What to do:**
1. Go to **"Actions"** tab
2. Take screenshot showing:
   - List of workflow runs
   - Green checkmarks (success)
   - Or red X (if any failed)
   - Yellow circles (if running)
   - Workflow names and timestamps

**Save as:** `actions-overview-screenshot.png`

---

## Summary of What You Have:

### ✅ Already Created:
- README.md with Markdown elements (Q1)
- CODE_OF_CONDUCT.md (Q3)
- CONTRIBUTING.md
- Project structure: src/, tests/, docs/, assets/ (Q7)
- 3 meaningful commits (Q6) - TAKE SCREENSHOT NOW!
- index.html for GitHub Pages (Q4)
- hello-actions.yml workflow (Q12)
- test-workflow.yml workflow (Q14)
- requirements.txt
- Calculator source code
- Unit tests
- Theory answers document

### 🔲 You Need to Do:
1. **Create GitHub repository** and push code
2. **Take Screenshot 1** (git log) - YOU CAN DO THIS NOW!
3. **Enable GitHub Pages** and take Screenshot 4
4. **Create GitHub Wiki** page and take Screenshot 3
5. **Create 3 Issues** with labels and take Screenshot 7
6. **Create Milestone** and assign issues, take Screenshot 8
7. **Make commit with "Fixes #"** and take Screenshot 9
8. **Wait for Actions** to run and take Screenshots 5, 6, 10
9. **Take Screenshot 2** of rendered README on GitHub

---

## Theory Questions - Already Answered in docs/THEORY_ANSWERS.md

- **Q3:** Why Code of Conduct is essential
- **Q5:** GitHub Actions workflow interpretation
- **Q8:** Good vs bad commit messages
- **Q13:** How to read workflow logs

---

## Final Submission Checklist:

- [ ] Repository URL
- [ ] GitHub Pages live site URL
- [ ] All 10 screenshots in assets/ folder
- [ ] Wiki created with Project Overview page
- [ ] 3 issues created with labels
- [ ] 1 milestone created with 2 assigned issues
- [ ] Theory answers documented
- [ ] All commits pushed to GitHub

---

**REMEMBER:** Some screenshots can only be taken AFTER you push to GitHub and actions run!
