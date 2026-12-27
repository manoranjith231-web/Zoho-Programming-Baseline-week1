# Create the GitHub Repository

Complete these steps yourself. Do not share your password or access token.

## 1. Create a repository on GitHub
1. Sign in to GitHub.
2. Choose **New repository**.
3. Repository name suggestion: `Zoho-Week1-Programming-Baseline`.
4. Choose Public only if you are comfortable making the work public and your college permits it; otherwise choose Private.
5. For a simple first push, create the repository without adding a README, licence or `.gitignore` (this folder already contains those files).
6. Copy the repository's HTTPS URL.

## 2. Initialise and commit locally
Open the terminal in this project folder and run:
```bash
git init
git add .
git status
git commit -m "Complete Zoho Week 1 baseline and programming exercises"
```

If Git asks for identity and you have not configured it before:
```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```
Use your own details. Then retry the commit.

## 3. Connect and push
Replace the example URL with your actual repository URL:
```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Zoho-Week1-Programming-Baseline.git
git push -u origin main
```

If `origin` already exists, inspect it with `git remote -v` rather than blindly adding it again.

## 4. Record proof
- Repository URL:
- First commit hash (`git log -1 --oneline`):
- Push date:
- Screenshot filename:

Never paste passwords, personal access tokens, or private credentials into the report or screenshots.
