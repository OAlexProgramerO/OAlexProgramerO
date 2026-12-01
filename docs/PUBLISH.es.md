# Publicar

[English](PUBLISH.md) · Español

Cada comando de abajo está pensado para copiarse tal cual. Reemplaza `ID` en el correo noreply por el número que GitHub muestra en Settings, Emails.

## 0. Revisa las herramientas

```powershell
git --version
python --version
gh --version
```

¿Falta alguna? En Windows:

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
winget install --id GitHub.cli -e
```

Cierra y vuelve a abrir la terminal después. `gh` es opcional: la ruta B de abajo funciona sin él.

## 1. Descomprime

```powershell
New-Item -ItemType Directory -Force "$HOME\Projects" | Out-Null
Expand-Archive -Path "$HOME\Downloads\OAlexProgramerO.zip" -DestinationPath "$HOME\Projects" -Force
cd "$HOME\Projects\OAlexProgramerO"
```

macOS o Linux:

```bash
mkdir -p ~/projects && unzip -q ~/Downloads/OAlexProgramerO.zip -d ~/projects
cd ~/projects/OAlexProgramerO
```

## 2. Reconstruye una vez para confirmar que todo funciona

```powershell
python tools/build.py
git status
```

En macOS o Linux usa `python3`. La primera ejecución imprime `build complete`.

## 3. Crea el repositorio local

```powershell
git init -b main
git config user.name "OAlexProgramerO"
git config user.email "ID+OAlexProgramerO@users.noreply.github.com"
git add .
git status
git commit -m "feat(portfolio): initial portfolio hub"
```

Las dos líneas `git config` son locales a este repositorio, así que tus otros repositorios conservan su propia identidad. Si aparece una advertencia sobre saltos de línea, ignórala: `.gitattributes` ya los normaliza.

## 4. Crea el repositorio en GitHub y sube

### Ruta A: con GitHub CLI

```powershell
gh auth login
gh repo create OAlexProgramerO --public --description "Portfolio of end-to-end software, data and ML projects" --source=. --remote=origin --push
```

### Ruta B: con el sitio web

Crea `OAlexProgramerO` como repositorio público con todas las opciones de inicialización apagadas (sin README, sin .gitignore, sin licencia) y luego:

```powershell
git remote add origin https://github.com/OAlexProgramerO/OAlexProgramerO.git
git push -u origin main
```

El primer push abre un inicio de sesión en el navegador mediante Git Credential Manager.

## 5. Deja que los workflows escriban

```powershell
gh api -X PUT repos/OAlexProgramerO/OAlexProgramerO/actions/permissions/workflow -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false
gh workflow run profile-data.yml
gh run list --workflow profile-data.yml --limit 3
gh run watch
git pull --rebase
```

Sin `gh`: abre Settings, Actions, General, Workflow permissions, elige Read and write permissions y guarda; luego abre la pestaña Actions, selecciona `profile-data` y pulsa Run workflow. Cuando termine la ejecución, `git pull --rebase` trae a tu computador las estadísticas y la serpiente generadas.

## 6. Revisa el resultado

```powershell
gh repo view OAlexProgramerO/OAlexProgramerO --web
```

Abre la página de tu perfil, cambia GitHub entre modo claro y oscuro y confirma que se vean el banner, la terminal, las tarjetas y las estadísticas. En la pestaña Actions tanto `assets` como `profile-data` deben estar en verde.

## 7. Pulido (opcional)

```powershell
gh repo edit OAlexProgramerO/OAlexProgramerO --add-topic portfolio --add-topic github-profile --add-topic software-engineering
gh repo edit OAlexProgramerO/pqrs-flow --add-topic nodejs --add-topic express --add-topic sqlite --add-topic accessibility
gh repo edit OAlexProgramerO/wifi-tunja-smart-predictor --add-topic machine-learning --add-topic fastapi --add-topic streamlit --add-topic scikit-learn
```

Fija tus dos repositorios de proyecto con el botón Customize your pins de tu perfil, un paso que solo existe en el sitio web.

## 8. Ciclo diario

```powershell
python tools/build.py
git add .
git commit -m "feat(portfolio): describe el cambio"
git pull --rebase
git push
```

Ejecuta primero `git pull --rebase` porque el workflow diario también hace commits en `main`.

## Solución de problemas

| Síntoma | Solución |
| --- | --- |
| El README del perfil no aparece | el repositorio debe ser público y llamarse exactamente como tu usuario |
| `git push` es rechazado | `git pull --rebase` y vuelve a subir |
| El workflow falla con un error de permisos | paso 5, permisos del workflow en Read and write |
| Algo falló en Actions | `gh run view --log-failed` |
| Una imagen se ve rota | confirma que el archivo exista en `assets/`, sube y refresca con Ctrl+F5 |
| Las estadísticas siguen con guiones | el workflow `profile-data` aún no corrió; ejecútalo una vez |
