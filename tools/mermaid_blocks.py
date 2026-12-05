def T(lang, en, es):
    return en if lang == "en" else es


def pqrs_login(lang):
    return """sequenceDiagram
    autonumber
    actor Staff as %s
    participant API as Express API
    participant DB as SQLite
    Staff->>API: %s
    API->>API: %s
    API->>DB: %s
    API->>API: %s
    opt %s
        Staff->>API: %s
        API->>API: %s
    end
    API->>DB: %s
    API-->>Staff: %s
    Staff->>API: %s
    API->>DB: %s
""" % (
        T(lang, "Staff member", "Persona del personal"),
        T(lang, "email and password", "correo y contraseña"),
        T(lang, "rate limit per address and per account", "límite por dirección y por cuenta"),
        T(lang, "read the account and its scrypt hash", "leer la cuenta y su hash scrypt"),
        T(lang, "verify the password, one error for every failure", "verificar la contraseña, un solo error para cualquier falla"),
        T(lang, "MFA enabled", "MFA activado"),
        T(lang, "TOTP code or recovery code", "código TOTP o código de recuperación"),
        T(lang, "verify the second factor", "verificar el segundo factor"),
        T(lang, "store only the SHA-256 hash of the session token", "guardar solo el hash SHA-256 del token de sesión"),
        T(lang, "cookie with __Host- prefix, HttpOnly and SameSite=Strict", "cookie con prefijo __Host-, HttpOnly y SameSite=Strict"),
        T(lang, "request that changes data plus CSRF token", "solicitud que cambia datos más token CSRF"),
        T(lang, "change and audit row in one transaction", "cambio y fila de auditoría en una transacción"),
    )


def pqrs_lookup(lang):
    return """sequenceDiagram
    autonumber
    actor Citizen as %s
    participant API as Express API
    participant DB as SQLite
    Citizen->>API: %s
    API->>API: %s
    API->>DB: %s
    alt %s
        DB-->>API: %s
        API-->>Citizen: %s
    else %s
        API-->>Citizen: %s
    end
""" % (
        T(lang, "Citizen", "Ciudadanía"),
        T(lang, "case number and original email", "número de caso y correo original"),
        T(lang, "rate limit per case number", "límite por número de caso"),
        T(lang, "select by case number and email", "consultar por número de caso y correo"),
        T(lang, "both match", "ambos coinciden"),
        T(lang, "status, type, dates and published response", "estado, tipo, fechas y respuesta publicada"),
        T(lang, "progress timeline and official response", "línea de tiempo y respuesta oficial"),
        T(lang, "no match", "no coinciden"),
        T(lang, "404, the same answer as an unknown case", "404, la misma respuesta que un caso inexistente"),
    )


def pqrs_status(lang):
    return """stateDiagram-v2
    direction LR
    state "%s" as Filed
    state "%s" as InProgress
    state "%s" as Answered
    state "%s" as Closed
    [*] --> Filed
    Filed --> InProgress
    InProgress --> Answered
    Answered --> Closed
    Closed --> [*]
    note right of Closed
        %s
    end note
""" % (
        T(lang, "Filed", "Radicada"),
        T(lang, "In progress", "En proceso"),
        T(lang, "Answered", "Respondida"),
        T(lang, "Closed", "Cerrada"),
        T(lang, "final state", "estado final"),
    )


def pqrs_outbox(lang):
    return """stateDiagram-v2
    direction LR
    [*] --> Queued: %s
    Queued --> Sending: %s
    Sending --> Sent: %s
    Sending --> Retrying: %s
    Retrying --> Sending: %s
    Sending --> Failed: %s
    Sent --> [*]
    Failed --> [*]
""" % (
        T(lang, "same transaction as the change", "misma transacción del cambio"),
        T(lang, "worker claims the row", "el worker reclama la fila"),
        T(lang, "SMTP accepts", "SMTP acepta"),
        T(lang, "transient failure", "falla transitoria"),
        T(lang, "bounded exponential backoff", "espera exponencial acotada"),
        T(lang, "permanent failure", "falla permanente"),
    )


def pqrs_er(lang):
    return """erDiagram
    REQUEST ||--o{ STATUS_AUDIT : records
    REQUEST ||--o{ ATTACHMENT : has
    REQUEST ||--o{ REPLY : has
    REQUEST ||--|| DEADLINE_SNAPSHOT : captures
    REQUEST ||--o{ EMAIL_OUTBOX : queues
    STAFF_ACCOUNT ||--o{ SESSION : opens
    STAFF_ACCOUNT ||--o{ MFA_CODE : owns
    STAFF_ACCOUNT ||--o{ STATUS_AUDIT : acts_in
    DEADLINE_RULE ||--o{ DEADLINE_SNAPSHOT : copied_into
    HOLIDAY }o--o{ DEADLINE_SNAPSHOT : listed_in
    REQUEST {
        string case_number
        string type
        string status
        string requester_email
    }
    SESSION {
        string token_hash
        datetime idle_expiry
        datetime absolute_expiry
    }
"""


def wifi_scenario(lang):
    return """sequenceDiagram
    autonumber
    actor User as %s
    participant UI as Streamlit
    participant API as FastAPI
    participant SC as %s
    participant ML as %s
    User->>UI: %s
    UI->>API: POST /scenario/predict
    API->>SC: %s
    SC-->>API: %s
    API->>ML: %s
    ML-->>API: %s
    API-->>UI: %s
    UI-->>User: %s
""" % (
        T(lang, "User", "Usuario"),
        T(lang, "Scenario builder", "Constructor de escenarios"),
        T(lang, "Models", "Modelos"),
        T(lang, "zone, date and time, capacity", "zona, fecha y hora, capacidad"),
        T(lang, "resolve synthetic access points and historical analogs", "resolver puntos de acceso sintéticos y análogos históricos"),
        T(lang, "prediction-time features", "features con semántica de tiempo de predicción"),
        T(lang, "classifier and regressor", "clasificador y regresor"),
        T(lang, "class, score, estimate and interval", "clase, puntaje, estimación e intervalo"),
        T(lang, "response", "respuesta"),
        T(lang, "result and optional saved experiment", "resultado y experimento guardado opcional"),
    )


def wifi_governance(lang):
    return """flowchart LR
    E[%s] --> C[%s]
    C --> G{%s}
    G --> P[%s]
    P --> PR[%s]
    PR --> A[%s]
    A --> X[%s]
    X --> V[%s]
    V --> H[(%s)]
    H --> S[%s]
""" % (
        T(lang, "Experiment run", "Ejecución de experimento"),
        T(lang, "Pairwise comparison", "Comparación por pares"),
        T(lang, "Acceptance gates", "Compuertas de aceptación"),
        T(lang, "Named policy version", "Versión de política"),
        T(lang, "Immutable policy run", "Ejecución de política inmutable"),
        T(lang, "Audit event with SHA-256", "Evento de auditoría con SHA-256"),
        T(lang, "JSON or CSV export and manifest", "Exporte JSON o CSV y manifiesto"),
        T(lang, "Offline verifier", "Verificador sin conexión"),
        T(lang, "Verification history", "Historial de verificación"),
        T(lang, "Summary and consistency check", "Resumen y chequeo de consistencia"),
    )


BLOCKS = {
    "pqrs-login": pqrs_login,
    "pqrs-lookup": pqrs_lookup,
    "pqrs-status": pqrs_status,
    "pqrs-outbox": pqrs_outbox,
    "pqrs-er": pqrs_er,
    "wifi-scenario": wifi_scenario,
    "wifi-governance": wifi_governance,
}


def stack_status(d):
    return {it["name"]: it["status"] for cat in d["stack"] for it in cat["items"]}


def analytics(d, lang):
    status = stack_status(d)
    items = [it for cat in d["stack"] for it in cat["items"]]
    counts = {s: sum(1 for it in items if it["status"] == s) for s in ("proven", "building", "planned")}
    out = []
    out.append("```mermaid\npie showData title %s\n    \"%s\" : %d\n    \"%s\" : %d\n    \"%s\" : %d\n```\n" % (
        T(lang, "Stack coverage", "Cobertura del stack"),
        T(lang, "Proven", "Demostrado"), counts["proven"],
        T(lang, "In development", "En desarrollo"), counts["building"],
        T(lang, "Planned", "Planeado"), counts["planned"]))
    cats = []
    proven_n, total_n = [], []
    short = {"en": ["Languages", "Frameworks", "Data", "Security", "Tooling"], "es": ["Lenguajes", "Frameworks", "Datos", "Seguridad", "Herramientas"]}[lang]
    for cat in d["stack"]:
        its = cat["items"]
        proven_n.append(sum(1 for it in its if it["status"] == "proven"))
        total_n.append(len(its))
    out.append("```mermaid\nxychart-beta\n    title \"%s\"\n    x-axis [%s]\n    y-axis \"%s\" 0 --> %d\n    bar [%s]\n    line [%s]\n```\n" % (
        T(lang, "Proven technologies against the category total", "Tecnologías demostradas frente al total de la categoría"),
        ", ".join(short), T(lang, "Technologies", "Tecnologías"), max(total_n) + 1,
        ", ".join(str(x) for x in proven_n), ", ".join(str(x) for x in total_n)))
    effort = {"S": 0.18, "M": 0.5, "L": 0.82}
    pts = []
    k = 0
    for p in d["projects"]:
        if p["section"] == "featured" or "effort" not in p:
            continue
        unproven = len([x for x in p.get("proves", []) if status.get(x, "planned") != "proven"])
        y = min(0.9, 0.12 + unproven * 0.2)
        x = effort[p["effort"]]
        x = min(0.95, max(0.05, x + ((k % 3) - 1) * 0.045))
        y = min(0.95, max(0.05, y + (((k // 3) % 3) - 1) * 0.035))
        pts.append("    %s: [%.2f, %.2f]" % (p["id"], x, y))
        k += 1
    out.append("```mermaid\nquadrantChart\n    title %s\n    x-axis %s --> %s\n    y-axis %s --> %s\n    quadrant-1 %s\n    quadrant-2 %s\n    quadrant-3 %s\n    quadrant-4 %s\n%s\n```\n" % (
        T(lang, "Effort against new stack evidence", "Esfuerzo frente a nueva evidencia del stack"),
        T(lang, "Less effort", "Menos esfuerzo"), T(lang, "More effort", "Más esfuerzo"),
        T(lang, "Less new evidence", "Menos evidencia nueva"), T(lang, "More new evidence", "Más evidencia nueva"),
        T(lang, "Big bets", "Apuestas grandes"), T(lang, "Quick wins", "Victorias rápidas"),
        T(lang, "Nice to have", "Deseable"), T(lang, "Heavy lifts", "Trabajo pesado"),
        "\n".join(pts)))
    mm = ["mindmap", "  root((%s))" % T(lang, "Stack", "Stack")]
    for cat in d["stack"]:
        mm.append("    %s" % cat["name"][lang])
        for it in cat["items"]:
            nm = d.get("terms", {}).get(it["name"], it["name"]) if lang == "es" else it["name"]
            mm.append("      %s" % nm.replace("(", "").replace(")", ""))
    out.append("```mermaid\n%s\n```\n" % "\n".join(mm))
    tl = ["timeline", "    title %s" % T(lang, "Roadmap by phase", "Roadmap por fase")]
    for key, lab in (("now", T(lang, "Now", "Ahora")), ("next", T(lang, "Next", "Siguiente")), ("later", T(lang, "Later", "Después"))):
        names = [p["id"] for p in d["projects"] if p.get("phase") == key]
        tl.append("    %s : %s" % (lab, " : ".join(names)))
    out.append("```mermaid\n%s\n```\n" % "\n".join(tl))
    return "\n".join(out)
