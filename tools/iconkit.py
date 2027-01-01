import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
_path = HERE / "icon_data.json"
DATA = json.loads(_path.read_text(encoding="utf-8"))["icons"] if _path.exists() else {}

ALIASES = {
    "Python": "python", "JavaScript": "javascript", "Vanilla JavaScript": "javascript", "JS": "javascript",
    "Java": "openjdk", "Java 21": "openjdk", "Java 25": "openjdk", "PHP": "php", "PHP 8": "php",
    "Node.js": "nodedotjs", "Node.js 22": "nodedotjs", "Express": "express", "FastAPI": "fastapi",
    "Streamlit": "streamlit", "Spring Boot": "springboot", "Laravel": "laravel", "Angular": "angular",
    "TypeScript": "typescript", "SQLite": "sqlite", "better-sqlite3": "sqlite", "scikit-learn": "scikitlearn",
    "scikit-learn Pipelines": "scikitlearn", "PostgreSQL": "postgresql", "MySQL": "mysql", "MongoDB": "mongodb",
    "Docker": "docker", "Docker Compose": "docker", "GitHub Actions": "githubactions", "Git": "git",
    "GitHub": "github", "Linux": "linux", "Figma": "figma", "Solidity": "solidity", "ESLint": "eslint",
    "Prettier": "prettier", "pytest": "pytest", "Ruff": "ruff", "Bash": "gnubash", "HTML5": "html5",
    "Markdown": "markdown", "JSON": "json", "YAML": "yaml", "Mermaid": "mermaid", "npm": "npm",
    "Dependabot": "dependabot", "pre-commit": "precommit", "Swagger": "swagger", "Terraform": "terraform",
}


def slug_for(name):
    return ALIASES.get(name)


def luminance(hex_):
    r, g, b = (int(hex_[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def color_for(slug):
    hx = DATA[slug]["hex"]
    return "#e9d5ff" if luminance(hx) < 0.3 else "#" + hx.lower()


def has(name):
    s = slug_for(name)
    return bool(s and s in DATA)


def _icon(name, x, y, size=16):
    s = slug_for(name)
    if not s or s not in DATA:
        return ""
    k = size / 24.0
    return '<path transform="translate(%.1f,%.1f) scale(%.4f)" d="%s" fill="%s"/>' % (x, y, k, DATA[s]["path"], color_for(s))


def _raw(slug, x, y, size=16, color=None):
    if slug not in DATA:
        return ""
    k = size / 24.0
    return '<path transform="translate(%.1f,%.1f) scale(%.4f)" d="%s" fill="%s"/>' % (x, y, k, DATA[slug]["path"], color or color_for(slug))


def _wrap(s):
    return '<g class="lg">%s</g>' % s if s else s


def icon(*args, **kwargs):
    return _wrap(_icon(*args, **kwargs))


def raw(*args, **kwargs):
    return _wrap(_raw(*args, **kwargs))
