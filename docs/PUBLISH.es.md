# Publicar

[English](PUBLISH.md) · Español

Cada comando de abajo está pensado para copiarse tal cual. Reemplaza `ID` en el correo noreply por el número que GitHub muestra en Settings, Emails.

## 0. Revisa las herramientas

```powershell
git --version
python --version
node --version
gh --version
```

¿Falta alguna? En Windows:

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
winget install --id OpenJS.NodeJS.LTS -e
winget install --id GitHub.cli -e
```

Cierra y vuelve a abrir la terminal después.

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

## 2. Instala y verifica

```powershell
npm ci
python tools/build.py
node tools/check.mjs
```

En macOS o Linux usa `python3`. El build imprime `build complete` y la verificación imprime `check passed`.

## 3. Publica con un solo comando

PowerShell:

```powershell
.\tools\publish.ps1 -NoreplyId ID -Issues
```

Bash:

```bash
bash tools/publish.sh --noreply-id ID --issues
```

Agrega `-DryRun` o `--dry-run` primero para imprimir cada paso sin ejecutarlo. El script construye, verifica, crea el repositorio local con tu identidad noreply, activa el hook de pre-push, crea el repositorio público, habilita los permisos de los workflows, inicia el workflow `profile-data`, define los topics y, con la opción de issues, crea los issues del roadmap con etiquetas. ¿Prefieres ver cada comando? Los pasos 4 a 8 hacen lo mismo a mano.

## 4. Repositorio local

```powershell
git init -b main
git config user.name "OAlexProgramerO"
git config user.email "ID+OAlexProgramerO@users.noreply.github.com"
git config core.hooksPath .githooks
git add .
git commit -m "feat(portfolio): initial portfolio hub"
```

Las líneas de identidad son locales a este repositorio, así que tus otros repositorios conservan la suya.

## 5. Crea el repositorio y sube

Con GitHub CLI:

```powershell
gh auth login
gh repo create OAlexProgramerO --public --description "Portfolio of end-to-end software, data and ML projects" --source=. --remote=origin --push
```

Con el sitio web: crea `OAlexProgramerO` como repositorio público con todas las opciones de inicialización apagadas y luego:

```powershell
git remote add origin https://github.com/OAlexProgramerO/OAlexProgramerO.git
git push -u origin main
```

## 6. Deja que los workflows escriban

```powershell
gh api -X PUT repos/OAlexProgramerO/OAlexProgramerO/actions/permissions/workflow -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false
gh workflow run profile-data.yml
gh run watch
git pull --rebase
```

Sin `gh`: Settings, Actions, General, Workflow permissions, Read and write permissions y luego ejecuta `profile-data` desde la pestaña Actions. La primera ejecución reemplaza los marcadores por tus estadísticas, actividad reciente, calendario 3D y serpiente, y reconstruye el README.

## 7. Imágenes de vista previa social

Sube cada PNG a mano en Settings, Social preview del repositorio, que no tiene API.

| Repositorio | Imagen |
| --- | --- |
| `OAlexProgramerO` | `assets/social/profile.png` |
| `pqrs-flow` | `assets/social/pqrs-flow.png` |
| `wifi-tunja-smart-predictor` | `assets/social/wifi-tunja-smart-predictor.png` |

## 8. Issues del roadmap y tablero de proyecto

Omite esto si usaste `--issues`; si no:

```bash
bash tools/create_roadmap_issues.sh OAlexProgramerO/OAlexProgramerO
```

Para un tablero, dale al CLI el alcance de proyectos, créalo y agrega todos los issues del roadmap:

```bash
gh auth refresh -s project
gh project create --owner "@me" --title "Portfolio roadmap"
gh project list --owner "@me"
gh issue list -R OAlexProgramerO/OAlexProgramerO --label roadmap --json url --jq '.[].url' | while read -r url; do gh project item-add 1 --owner "@me" --url "$url"; done
```

Reemplaza `1` por el número de proyecto que imprime `gh project list`. En PowerShell la última línea es:

```powershell
gh issue list -R OAlexProgramerO/OAlexProgramerO --label roadmap --json url --jq '.[].url' | ForEach-Object { gh project item-add 1 --owner "@me" --url $_ }
```

## 9. Revisa el resultado

```powershell
gh repo view OAlexProgramerO/OAlexProgramerO --web
```

Abre el perfil, cambia GitHub entre modo claro y oscuro y confirma que se vean el banner, la terminal, las tarjetas, las insignias y las estadísticas. En la pestaña Actions `quality`, `codeql` y `profile-data` deben estar en verde. Para confirmar qué versión de Mermaid usa GitHub, consulta el diagrama info en la documentación de GitHub sobre creación de diagramas.

## 10. Pulido

```powershell
gh repo edit OAlexProgramerO/pqrs-flow --add-topic nodejs --add-topic express --add-topic sqlite --add-topic accessibility
gh repo edit OAlexProgramerO/wifi-tunja-smart-predictor --add-topic machine-learning --add-topic fastapi --add-topic streamlit --add-topic scikit-learn
```

Fija tus dos repositorios de proyecto con el botón Customize your pins de tu perfil, un paso que solo existe en el sitio web.

## 11. Ciclo diario

```powershell
python tools/build.py
git add .
git commit -m "feat(portfolio): describe el cambio"
git pull --rebase
git push
```

Ejecuta primero `git pull --rebase` porque el workflow diario también hace commits en `main`. El hook de pre-push reconstruye y verifica antes de que algo salga de tu computador.

## Solución de problemas

| Síntoma | Solución |
| --- | --- |
| El README del perfil no aparece | el repositorio debe ser público y llamarse exactamente como tu usuario |
| `git push` es rechazado | `git pull --rebase` y vuelve a subir |
| El workflow falla con un error de permisos | paso 6, permisos del workflow en Read and write |
| Algo falló en Actions | `gh run view --log-failed` |
| Falta el calendario 3D o la serpiente | esos pasos pueden fallar; los marcadores se quedan hasta que una ejecución funcione |
| Una imagen se ve rota | confirma que el archivo exista en `assets/`, sube y refresca con Ctrl+F5 |
| Las estadísticas siguen con guiones | el workflow `profile-data` aún no corrió; ejecútalo una vez |
| El hook de pre-push bloquea un push | ejecuta `python tools/build.py`, haz commit de lo que cambió y sube de nuevo |
