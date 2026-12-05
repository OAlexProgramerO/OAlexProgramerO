# Publish

English · [Español](PUBLISH.es.md)

Every command below is meant to be copied as is. Replace `ID` in the noreply email with the number shown in GitHub under Settings, Emails.

## 0. Check the tools

```powershell
git --version
python --version
node --version
gh --version
```

Missing one? On Windows:

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
winget install --id OpenJS.NodeJS.LTS -e
winget install --id GitHub.cli -e
```

Close and reopen the terminal afterwards.

## 1. Unzip

```powershell
New-Item -ItemType Directory -Force "$HOME\Projects" | Out-Null
Expand-Archive -Path "$HOME\Downloads\OAlexProgramerO.zip" -DestinationPath "$HOME\Projects" -Force
cd "$HOME\Projects\OAlexProgramerO"
```

macOS or Linux:

```bash
mkdir -p ~/projects && unzip -q ~/Downloads/OAlexProgramerO.zip -d ~/projects
cd ~/projects/OAlexProgramerO
```

## 2. Install and verify

```powershell
npm ci
python tools/build.py
node tools/check.mjs
```

On macOS or Linux use `python3`. The build prints `build complete` and the check prints `check passed`.

## 3. Publish with one command

PowerShell:

```powershell
.\tools\publish.ps1 -NoreplyId ID -Issues
```

Bash:

```bash
bash tools/publish.sh --noreply-id ID --issues
```

Add `-DryRun` or `--dry-run` first to print every step without running it. The script builds, checks, creates the local repository with your noreply identity, enables the pre-push hook, creates the public repository, enables workflow permissions, starts the `profile-data` workflow, sets topics and, with the issues option, creates the labeled roadmap issues. Prefer to see each command? Steps 4 to 8 do the same by hand.

## 4. Local repository

```powershell
git init -b main
git config user.name "OAlexProgramerO"
git config user.email "ID+OAlexProgramerO@users.noreply.github.com"
git config core.hooksPath .githooks
git add .
git commit -m "feat(portfolio): initial portfolio hub"
```

The identity lines are local to this repository, so your other repositories keep their own.

## 5. Create the repository and push

With the GitHub CLI:

```powershell
gh auth login
gh repo create OAlexProgramerO --public --description "Portfolio of end-to-end software, data and ML projects" --source=. --remote=origin --push
```

With the website: create `OAlexProgramerO` as a public repository with every initialization option off, then:

```powershell
git remote add origin https://github.com/OAlexProgramerO/OAlexProgramerO.git
git push -u origin main
```

## 6. Let the workflows write

```powershell
gh api -X PUT repos/OAlexProgramerO/OAlexProgramerO/actions/permissions/workflow -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false
gh workflow run profile-data.yml
gh run watch
git pull --rebase
```

Without `gh`: Settings, Actions, General, Workflow permissions, Read and write permissions, then run `profile-data` from the Actions tab. The first run replaces the placeholders with your stats, recent activity, 3D calendar and snake, and rebuilds the README.

## 7. Social preview images

Upload each PNG by hand in the repository's Settings, Social preview, which has no API.

| Repository | Image |
| --- | --- |
| `OAlexProgramerO` | `assets/social/profile.png` |
| `pqrs-flow` | `assets/social/pqrs-flow.png` |
| `wifi-tunja-smart-predictor` | `assets/social/wifi-tunja-smart-predictor.png` |

## 8. Roadmap issues and a project board

Skip this if you used `--issues`; otherwise:

```bash
bash tools/create_roadmap_issues.sh OAlexProgramerO/OAlexProgramerO
```

For a board, give the CLI the project scope, create it and add every roadmap issue:

```bash
gh auth refresh -s project
gh project create --owner "@me" --title "Portfolio roadmap"
gh project list --owner "@me"
gh issue list -R OAlexProgramerO/OAlexProgramerO --label roadmap --json url --jq '.[].url' | while read -r url; do gh project item-add 1 --owner "@me" --url "$url"; done
```

Replace `1` with the project number printed by `gh project list`. In PowerShell the last line is:

```powershell
gh issue list -R OAlexProgramerO/OAlexProgramerO --label roadmap --json url --jq '.[].url' | ForEach-Object { gh project item-add 1 --owner "@me" --url $_ }
```

## 9. Check the result

```powershell
gh repo view OAlexProgramerO/OAlexProgramerO --web
```

Open the profile, switch GitHub between light and dark mode and confirm that the banner, terminal, cards, badges and stats show. In the Actions tab `quality`, `codeql` and `profile-data` should be green. To confirm which Mermaid version GitHub runs, see the info diagram in the GitHub documentation on creating diagrams.

## 10. Polish

```powershell
gh repo edit OAlexProgramerO/pqrs-flow --add-topic nodejs --add-topic express --add-topic sqlite --add-topic accessibility
gh repo edit OAlexProgramerO/wifi-tunja-smart-predictor --add-topic machine-learning --add-topic fastapi --add-topic streamlit --add-topic scikit-learn
```

Pin your two project repositories from the Customize your pins button on your profile, a step that only exists in the website.

## 11. Everyday loop

```powershell
python tools/build.py
git add .
git commit -m "feat(portfolio): describe the change"
git pull --rebase
git push
```

Run `git pull --rebase` first because the daily workflow also commits to `main`. The pre-push hook rebuilds and checks before anything leaves your computer.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Profile README does not show | the repository must be public and named exactly like your username |
| `git push` is rejected | `git pull --rebase`, then push again |
| Workflow fails with a permission error | step 6, workflow permissions set to Read and write |
| Something failed in Actions | `gh run view --log-failed` |
| The 3D calendar or snake is missing | those steps are allowed to fail; the placeholders stay until a run succeeds |
| An image looks broken | confirm the file exists in `assets/`, push, then hard refresh with Ctrl+F5 |
| Stats still show dashes | the `profile-data` workflow has not run yet; run it once |
| The pre-push hook blocks a push | run `python tools/build.py`, commit what changed, push again |
