param(
    [Parameter(Mandatory = $true)][string]$NoreplyId,
    [string]$Owner = "OAlexProgramerO",
    [switch]$Issues,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

function Invoke-Step {
    param([string]$Label, [scriptblock]$Action)
    Write-Host "+ $Label"
    if (-not $DryRun) {
        $global:LASTEXITCODE = 0
        & $Action
        if ($LASTEXITCODE -ne 0) {
            throw "Step failed: $Label"
        }
    }
}

foreach ($tool in @("git", "node", "gh")) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        Write-Host "Missing tool: $tool"
        if (-not $DryRun) { exit 1 }
    }
}

$py = "python"
if (-not (Get-Command python -ErrorAction SilentlyContinue)) { $py = "python3" }

if (-not (Test-Path "node_modules")) {
    Invoke-Step "npm ci" { npm ci }
}
Invoke-Step "$py tools/build.py" { & $py tools/build.py }
Invoke-Step "node tools/check.mjs" { node tools/check.mjs }

if (-not (Test-Path ".git")) {
    Invoke-Step "git init -b main" { git init -b main }
}
Invoke-Step "git config user.name" { git config user.name $Owner }
Invoke-Step "git config user.email" { git config user.email "${NoreplyId}+${Owner}@users.noreply.github.com" }
Invoke-Step "git config core.hooksPath .githooks" { git config core.hooksPath .githooks }
Invoke-Step "git add ." { git add . }

git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
    Invoke-Step "git commit" { git commit -m "feat(portfolio): initial portfolio hub" }
}

if (-not $DryRun) {
    gh auth status *> $null
    if ($LASTEXITCODE -ne 0) { gh auth login }
}

git remote get-url origin *> $null
if ($LASTEXITCODE -eq 0) {
    Invoke-Step "git push -u origin main" { git push -u origin main }
} else {
    Invoke-Step "gh repo create" { gh repo create "$Owner/$Owner" --public --description "Portfolio of end-to-end software, data and ML projects" --source=. --remote=origin --push }
}

Invoke-Step "workflow permissions" { gh api -X PUT "repos/$Owner/$Owner/actions/permissions/workflow" -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false }
Invoke-Step "run profile-data" { gh workflow run profile-data.yml -R "$Owner/$Owner" }
Invoke-Step "topics" { gh repo edit "$Owner/$Owner" --add-topic portfolio --add-topic github-profile --add-topic software-engineering }

if ($Issues) {
    Invoke-Step "roadmap issues" { bash tools/create_roadmap_issues.sh "$Owner/$Owner" }
}

Write-Host "done. Open https://github.com/$Owner and check the Actions tab."
