#!/usr/bin/env bash
set -euo pipefail

OWNER="OAlexProgramerO"
NOREPLY_ID=""
DRY=0
ISSUES=0

usage() {
  echo "Usage: bash tools/publish.sh --noreply-id ID [--owner NAME] [--issues] [--dry-run]"
}

while [ $# -gt 0 ]; do
  case "$1" in
    --owner) OWNER="$2"; shift 2 ;;
    --noreply-id) NOREPLY_ID="$2"; shift 2 ;;
    --issues) ISSUES=1; shift ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "unknown option: $1"; usage; exit 2 ;;
  esac
done

if [ -z "$NOREPLY_ID" ]; then
  echo "--noreply-id is required (the number from GitHub Settings, Emails)"
  usage
  exit 2
fi

run() {
  echo "+ $*"
  if [ "$DRY" -eq 0 ]; then
    "$@"
  fi
}

need() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "missing tool: $1"
    if [ "$DRY" -eq 0 ]; then
      exit 1
    fi
  fi
}

need git
need node
need gh
PY=python3
command -v python3 >/dev/null 2>&1 || PY=python
need "$PY"

if [ ! -d node_modules ]; then
  run npm ci
fi
run "$PY" tools/build.py
run node tools/check.mjs

if [ ! -d .git ]; then
  run git init -b main
fi
run git config user.name "$OWNER"
run git config user.email "${NOREPLY_ID}+${OWNER}@users.noreply.github.com"
run git config core.hooksPath .githooks
run git add .
if ! git diff --cached --quiet 2>/dev/null; then
  run git commit -m "feat(portfolio): initial portfolio hub"
fi

if [ "$DRY" -eq 0 ]; then
  gh auth status >/dev/null 2>&1 || gh auth login
else
  echo "+ gh auth status || gh auth login"
fi

if git remote get-url origin >/dev/null 2>&1; then
  run git push -u origin main
else
  run gh repo create "$OWNER/$OWNER" --public --description "Portfolio of end-to-end software, data and ML projects" --source=. --remote=origin --push
fi

run gh api -X PUT "repos/$OWNER/$OWNER/actions/permissions/workflow" -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false
run gh workflow run profile-data.yml -R "$OWNER/$OWNER"
run gh repo edit "$OWNER/$OWNER" --add-topic portfolio --add-topic github-profile --add-topic software-engineering

if [ "$ISSUES" -eq 1 ]; then
  run bash tools/create_roadmap_issues.sh "$OWNER/$OWNER"
fi

echo "done. Open https://github.com/$OWNER and check the Actions tab."
