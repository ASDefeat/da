<#
PowerShell helper to initialize a git repo, enable LFS, and push to remote.
Edit the $remote variable to your GitHub HTTPS URL before running.
#>

$remote = Read-Host 'Enter remote repo URL (https://github.com/you/repo.git)'
if (-not $remote) { Write-Error 'Remote URL is required'; exit 1 }

# 기본 사용자 정보 (필요시 수정)
$defaultName = Read-Host 'Enter your name (default: andy lee)'
if (-not $defaultName) { $defaultName = 'andy lee' }
$defaultEmail = 'andy09091919@gmail.com'

# Initialize git if needed
if (-not (Test-Path .git)) {
    git init
    git branch -M main
}

# Set local git user config to provided name/email
git config user.name "$defaultName"
git config user.email "$defaultEmail"
Write-Output "Set git user.name=$defaultName and user.email=$defaultEmail"

# Configure LFS
if (-not (git lfs env > $null 2>&1)) {
    Write-Output 'Installing Git LFS...'
    git lfs install
}

# Track weights via LFS
git lfs track "*.pt"
git add .gitattributes

# Add and commit
git add .
git commit -m "Prepare project for submission"

# Add remote and push
git remote remove origin 2>$null
git remote add origin $remote
git push -u origin main

Write-Output 'Push complete. If push failed due to large files, consider uploading weights to Drive/HuggingFace and add links to README.'
