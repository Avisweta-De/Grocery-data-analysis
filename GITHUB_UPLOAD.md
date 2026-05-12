# 🚀 GitHub Upload Guide

Complete guide for uploading your project to GitHub.

## Prerequisites

- GitHub account (create at https://github.com)
- Git installed on your machine
- Project directory ready for upload

## Step-by-Step Guide

### 1. Create a New Repository on GitHub

1. Go to https://github.com/new
2. Enter repository name: `grocery-data-analysis-cloud-pipeline`
3. Add description: "Grocery store transaction analysis with Apriori and FP-Growth algorithms using cloud architecture"
4. Choose visibility:
   - **Public** - Anyone can see and fork
   - **Private** - Only you and collaborators
5. Check "Initialize this repository with a README" - **UNCHECK** (we have our own)
6. Click "Create repository"

### 2. Initialize Git Locally (if not already done)

```bash
cd c:\Users\avisw\Desktop\Data Analyst\MSD25001_Grocery-Data-Analysis-with-Cloud-Pipeline

# Initialize if needed
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Add project files and documentation"
```

### 3. Connect to GitHub Repository

```bash
# Add remote repository (replace USERNAME with your GitHub username)
git remote add origin https://github.com/USERNAME/grocery-data-analysis-cloud-pipeline.git

# Verify remote
git remote -v
```

### 4. Push to GitHub

```bash
# For first push
git branch -M main
git push -u origin main

# For subsequent pushes
git push origin main
```

### 5. Verify Upload

1. Go to your GitHub repository URL
2. Verify all files are present
3. Check that README.md displays correctly
4. Verify Actions tab shows workflows

---

## Post-Upload Customization

### Update README with Your Details

Replace placeholders in `README.md`:
- `yourusername` → your actual GitHub username
- Update any deployment links
- Add your personal information

### Enable GitHub Features

1. **Settings Tab**
   - Enable "Discussions" for Q&A
   - Enable "Sponsorships" if desired
   - Configure branch protection rules

2. **Actions Tab**
   - Verify workflows are enabled
   - Check recent workflow runs

3. **About Section**
   - Add project description
   - Add topics (tags): `data-analysis`, `apriori`, `fp-growth`, `cloud-pipeline`, `streamlit`
   - Add links to demo/website

### Add Collaborators (Optional)

1. Go to Settings → Collaborators
2. Click "Add people"
3. Search for GitHub usernames
4. Set appropriate permission levels

---

## Git Workflow for Future Updates

### Making Changes

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Make changes to files
# Edit files as needed

# Stage changes
git add .

# Commit with descriptive message
git commit -m "Add: feature description"

# Push to GitHub
git push origin feature/your-feature-name
```

### Creating Pull Requests

1. Go to your repository on GitHub
2. Click "Compare & pull request"
3. Add title and description
4. Click "Create pull request"
5. Wait for reviews/merge

### Keeping Branches Updated

```bash
# Fetch latest from main
git fetch origin

# Rebase your branch
git rebase origin/main

# Force push to remote
git push -f origin your-branch-name
```

---

## Important Files to Exclude

Ensure `.gitignore` contains (already configured):
- `__pycache__/` - Python cache files
- `*.pyc` - Compiled Python files
- `venv/` - Virtual environment
- `.env` - Environment variables
- `*.csv` - Large data files (optional)
- `.ipynb_checkpoints/` - Notebook checkpoints

---

## Best Practices

### Commit Messages

Use clear, descriptive commit messages:

```
❌ Bad:   "Fixed stuff"
✅ Good:  "Fix: correct data loading in ETL pipeline"

❌ Bad:   "Update"
✅ Good:  "Add: new visualization for customer analysis"

❌ Bad:   "asdf"
✅ Good:  "Docs: update README with cloud deployment instructions"
```

Format: `[Type]: Description`
- **Add**: New feature
- **Fix**: Bug fix
- **Docs**: Documentation
- **Refactor**: Code restructuring
- **Test**: Adding tests
- **Perf**: Performance improvements

### Branch Naming

Use descriptive branch names:
```
feature/add-new-algorithm
fix/data-loading-error
docs/update-setup-guide
refactor/optimize-queries
```

### Pull Request Guidelines

1. Keep PRs focused and manageable
2. Include detailed description
3. Link related issues (#123)
4. Request review from maintainers
5. Address review feedback promptly

---

## Troubleshooting

### "fatal: remote origin already exists"

```bash
git remote remove origin
git remote add origin https://github.com/USERNAME/repo-name.git
```

### "Updates were rejected"

```bash
# Pull latest changes first
git pull origin main

# Resolve conflicts if any, then push
git push origin main
```

### "Permission denied (publickey)"

1. Generate SSH key: `ssh-keygen -t ed25519 -C "your-email@example.com"`
2. Add key to GitHub: Settings → SSH and GPG keys
3. Use SSH URL instead of HTTPS

### Large File Errors

Use Git LFS for files > 100MB:
```bash
git lfs install
git lfs track "*.csv"
git add .gitattributes
git commit -m "Add: Git LFS tracking for large files"
```

---

## Next Steps

After uploading to GitHub:

1. ✅ Share repository link
2. ✅ Add project to portfolio
3. ✅ Invite collaborators
4. ✅ Set up CI/CD pipelines
5. ✅ Create releases/tags
6. ✅ Monitor repository activity
7. ✅ Respond to issues/PRs

---

## Useful GitHub Links

- [GitHub Docs](https://docs.github.com)
- [Git Cheat Sheet](https://github.github.com/training-kit/)
- [GitHub CLI](https://cli.github.com/)
- [GitHub Discussions](https://docs.github.com/en/discussions)

---

**Questions?** Check out the [CONTRIBUTING.md](../CONTRIBUTING.md) file or open an issue!
