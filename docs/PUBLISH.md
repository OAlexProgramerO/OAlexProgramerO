# Publish

English · [Español](PUBLISH.es.md)

Every command below is meant to be copied as is. Replace `ID` in the noreply email with the number shown in GitHub under Settings, Emails.

## 0. Check the tools

```powershell
git --version
python --version
gh --version
```

Missing one? On Windows:

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
winget install --id GitHub.cli -e
```

Close and reopen the terminal afterwards. `gh` is optional: path B below works without it.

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

## 2. Rebuild once to confirm everything works

```powershell
python tools/build.py
git status
```

On macOS or Linux use `python3`. The first run prints `build complete`.

## 3. Create the local repository

```powershell
git init -b main
git config user.name "OAlexProgramerO"
git config user.email "ID+OAlexProgramerO@users.noreply.github.com"
git add .
git status
git commit -m "feat(portfolio): initial portfolio hub"
```

The two `git config` lines are local to this repository, so your other repositories keep their own identity. If a warning about line endings appears, ignore it: `.gitattributes` already normalizes them.

## 4. Create the repository on GitHub and push

### Path A: with the GitHub CLI

```powershell
gh auth login
gh repo create OAlexProgramerO --public --description "Portfolio of end-to-end software, data and ML projects" --source=. --remote=origin --push
```

### Path B: with the website

Create `OAlexProgramerO` as a public repository with every initialization option off (no README, no .gitignore, no license), then:

```powershell
git remote add origin https://github.com/OAlexProgramerO/OAlexProgramerO.git
git push -u origin main
```

The first push opens a browser sign-in through Git Credential Manager.

## 5. Let the workflows write

```powershell
gh api -X PUT repos/OAlexProgramerO/OAlexProgramerO/actions/permissions/workflow -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false
gh workflow run profile-data.yml
gh run list --workflow profile-data.yml --limit 3
gh run watch
git pull --rebase
```

Without `gh`: open Settings, Actions, General, Workflow permissions, choose Read and write permissions and save; then open the Actions tab, select `profile-data` and press Run workflow. After the run finishes, `git pull --rebase` brings the generated stats and snake to your computer.

## 6. Check the result

```powershell
gh repo view OAlexProgramerO/OAlexProgramerO --web
```

Open the profile page, switch GitHub between light and dark mode and confirm that the banner, terminal, cards and stats show. In the Actions tab both `assets` and `profile-data` should be green.

## 7. Polish (optional)

```powershell
gh repo edit OAlexProgramerO/OAlexProgramerO --add-topic portfolio --add-topic github-profile --add-topic software-engineering
gh repo edit OAlexProgramerO/pqrs-flow --add-topic nodejs --add-topic express --add-topic sqlite --add-topic accessibility
gh repo edit OAlexProgramerO/wifi-tunja-smart-predictor --add-topic machine-learning --add-topic fastapi --add-topic streamlit --add-topic scikit-learn
```

Pin your two project repositories from the Customize your pins button on your profile, a step that only exists in the website.

## 8. Everyday loop

```powershell
python tools/build.py
git add .
git commit -m "feat(portfolio): describe the change"
git pull --rebase
git push
```

Run `git pull --rebase` first because the daily workflow also commits to `main`.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Profile README does not show | the repository must be public and named exactly like your username |
| `git push` is rejected | `git pull --rebase`, then push again |
| Workflow fails with a permission error | step 5, workflow permissions set to Read and write |
| Something failed in Actions | `gh run view --log-failed` |
| An image looks broken | confirm the file exists in `assets/`, push, then hard refresh with Ctrl+F5 |
| Stats still show dashes | the `profile-data` workflow has not run yet; run it once |
