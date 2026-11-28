from svgkit import C, svg, t, wrap_text, box, arrow, glow


def node(x, y, w, h, title, sub=None, color=None, fill=None, dashed=False, size=18, sub_w=None):
    color = color or C["teal"]
    extra = ' stroke-dasharray="6 6"' if dashed else ""
    b = '<rect x="%d" y="%d" width="%d" height="%d" rx="14" fill="%s" stroke="%s" stroke-width="2"%s/>' % (x, y, w, h, fill or C["panel"], color, extra)
    if sub:
        b += t(x + w / 2, y + 32, title, size, C["text"], 700, "middle")
        sw = sub_w or max(12, int(w / 8.4))
        wr, n = wrap_text(x + w / 2, y + 57, sub, sw, 15, C["muted"], line=20, anchor="middle")
        b += wr
    else:
        b += t(x + w / 2, y + h / 2 + 6, title, size, C["text"], 700, "middle")
    return b


def elbow(pts, color=None, flow=True, end=True):
    color = color or C["teal"]
    d = "M" + " L".join("%s %s" % p for p in pts)
    cls = ' class="fl"' if flow else ""
    m = ' marker-end="url(#arr)"' if end else ""
    return '<path d="%s" stroke="%s" stroke-width="2.2" fill="none"%s%s/>' % (d, color, cls, m)


PQRS_ARCH = {
    "en": {
        "title": "PQRS Flow architecture",
        "public": ("Public site", "submit and track"),
        "staff": ("Staff panel", "/admin behind login"),
        "shared": ("shared/validation.js", "same rules in browser and server"),
        "mw": "request id  ·  helmet  ·  CORS  ·  compression  ·  rate limits  ·  session + CSRF  ·  error handler",
        "mwl": "Middlewares",
        "row": (("Routes", "HTTP endpoints"), ("Controllers", "request to response"), ("Services", "business rules"), ("Repositories", "SQL only"), ("SQLite", "WAL and migrations")),
        "side": (("Outbox worker", "queued email with retries"), ("Attachments", "stored outside the web root"), ("Audit tables", "append-only triggers"), ("Backups", "coordinated with checksums")),
        "foot": "One process  ·  SQLite WAL  ·  non-root Docker image  ·  CI on Node 22 and 24",
    },
    "es": {
        "title": "Arquitectura de PQRS Flow",
        "public": ("Sitio público", "radicar y consultar"),
        "staff": ("Panel del personal", "/admin tras inicio de sesión"),
        "shared": ("shared/validation.js", "mismas reglas en navegador y servidor"),
        "mw": "id de solicitud  ·  helmet  ·  CORS  ·  compresión  ·  límites  ·  sesión + CSRF  ·  errores",
        "mwl": "Middlewares",
        "row": (("Rutas", "endpoints HTTP"), ("Controladores", "solicitud a respuesta"), ("Servicios", "reglas de negocio"), ("Repositorios", "solo SQL"), ("SQLite", "WAL y migraciones")),
        "side": (("Bandeja de correo", "envíos en cola con reintentos"), ("Adjuntos", "fuera de la raíz pública"), ("Tablas de auditoría", "triggers de solo escritura"), ("Respaldos", "coordinados con checksums")),
        "foot": "Un proceso  ·  SQLite WAL  ·  imagen Docker sin root  ·  CI en Node 22 y 24",
    },
}


def pqrs_architecture(lang):
    s = PQRS_ARCH[lang]
    b = ""
    b += node(60, 24, 250, 72, s["public"][0], s["public"][1], C["sky"], sub_w=28)
    b += node(330, 24, 250, 72, s["staff"][0], s["staff"][1], C["sky"], sub_w=28)
    b += node(620, 24, 420, 72, s["shared"][0], s["shared"][1], C["violet"], sub_w=50)
    b += elbow([(640, 96), (640, 236)], C["violet"])
    b += elbow([(185, 96), (185, 132)])
    b += elbow([(455, 96), (455, 132)])
    b += '<rect x="60" y="132" width="1080" height="58" rx="14" fill="#0c1d27" stroke="%s" stroke-width="2"/>' % C["step"]
    b += t(84, 166, s["mwl"], 17, C["teal"], 700)
    b += t(640, 166, s["mw"], 15, C["muted"], 600, "middle", True)
    b += elbow([(150, 190), (150, 238)])
    xs = [60 + i * 225 for i in range(5)]
    for i, (name, sub) in enumerate(s["row"]):
        col = C["amber"] if i == 4 else C["teal"]
        b += node(xs[i], 238, 180, 92, name, sub, col, sub_w=19)
        if i < 4:
            b += elbow([(xs[i] + 182, 284), (xs[i] + 223, 284)])
    bx = [60 + i * 280 for i in range(4)]
    targets = [(1030, 356), (810, 350), (840, 362), (1070, 368)]
    for i, (name, sub) in enumerate(s["side"]):
        cx = bx[i] + 120
        tx, ly = targets[i]
        b += elbow([(cx, 396), (cx, ly), (tx, ly), (tx, 332)], C["step"], True, True)
        b += node(bx[i], 396, 240, 84, name, sub, C["step"], sub_w=28)
    b += t(600, 524, s["foot"], 17, C["muted"], 600, "middle")
    return svg(1200, 548, b, s["title"])


LANES = {
    "en": {
        "title": "PQRS Flow request lifecycle",
        "citizen": "CITIZEN",
        "staff": "STAFF",
        "c": (("Submit", "validated in browser and server"), ("Case number", "PQRS-YYYY-NNNNNN"), ("Lookup", "case number + email"), ("Track", "timeline and official response")),
        "s": (("Sign in", "scrypt, sessions, TOTP MFA"), ("Review", "search, filters, deadlines"), ("Change status", "one transaction + audit row"), ("Publish response", "email queued in the outbox")),
        "l1": "request stored",
        "l2": "response published",
    },
    "es": {
        "title": "Ciclo de vida de una solicitud en PQRS Flow",
        "citizen": "CIUDADANÍA",
        "staff": "PERSONAL",
        "c": (("Radicar", "validado en navegador y servidor"), ("Número de caso", "PQRS-AAAA-NNNNNN"), ("Consultar", "número de caso + correo"), ("Seguimiento", "línea de tiempo y respuesta oficial")),
        "s": (("Iniciar sesión", "scrypt, sesiones, MFA TOTP"), ("Revisar", "búsqueda, filtros, plazos"), ("Cambiar estado", "una transacción + fila de auditoría"), ("Publicar respuesta", "correo en cola en la bandeja")),
        "l1": "solicitud guardada",
        "l2": "respuesta publicada",
    },
}


def pqrs_lanes(lang):
    s = LANES[lang]
    b = '<rect x="14" y="14" width="1172" height="180" rx="18" fill="#0c1d27" stroke="%s"/>' % C["line"]
    b += '<rect x="14" y="234" width="1172" height="180" rx="18" fill="#0c1d27" stroke="%s"/>' % C["line"]
    b += t(36, 44, s["citizen"], 14, C["sky"], 700, extra='letter-spacing="3"')
    b += t(36, 264, s["staff"], 14, C["teal"], 700, extra='letter-spacing="3"')
    xs = [70 + i * 276 for i in range(4)]
    for i in range(4):
        b += node(xs[i], 62, 236, 100, s["c"][i][0], s["c"][i][1], C["sky"], sub_w=27)
        b += node(xs[i], 282, 236, 100, s["s"][i][0], s["s"][i][1], C["teal"], sub_w=27)
        if i < 3:
            b += elbow([(xs[i] + 238, 112), (xs[i] + 274, 112)], C["sky"])
            b += elbow([(xs[i] + 238, 332), (xs[i] + 274, 332)], C["teal"])
    b += elbow([(xs[1] + 118, 164), (xs[1] + 118, 280)], C["violet"])
    b += t(xs[1] + 134, 228, s["l1"], 15, C["violet"], 600, mono=True)
    b += elbow([(xs[3] + 118, 280), (xs[3] + 118, 164)], C["violet"])
    b += t(xs[3] - 8, 228, s["l2"], 15, C["violet"], 600, "end", True)
    return svg(1200, 430, b, s["title"])


VERSIONS = {
    "en": {
        "title": "PQRS Flow version history",
        "phases": (
            ("0.0.x", "Foundation", "server, form, database"),
            ("0.1.x", "Public flow", "submit, case number, lookup, limits"),
            ("0.2 - 0.3", "Staff panel", "login, audit, roles, deadlines, attachments"),
            ("0.4 - 0.5", "Operations", "reports, CSV export, browser and a11y tests"),
            ("0.6 - 0.7", "Security", "TOTP MFA, security events, Docker"),
            ("0.8 - 0.9", "Resilience", "backups, restore, public timeline"),
            ("1.0.0", "Stable", "hardened email, final release"),
        ),
    },
    "es": {
        "title": "Historial de versiones de PQRS Flow",
        "phases": (
            ("0.0.x", "Base", "servidor, formulario, base de datos"),
            ("0.1.x", "Flujo público", "radicar, número de caso, consulta, límites"),
            ("0.2 - 0.3", "Panel interno", "login, auditoría, roles, plazos, adjuntos"),
            ("0.4 - 0.5", "Operación", "reportes, CSV, pruebas de navegador y a11y"),
            ("0.6 - 0.7", "Seguridad", "MFA TOTP, eventos de seguridad, Docker"),
            ("0.8 - 0.9", "Resiliencia", "respaldos, restauración, línea de tiempo"),
            ("1.0.0", "Estable", "correo reforzado, versión final"),
        ),
    },
}


def timeline(phases, title, last_color=None):
    n = len(phases)
    step = 960 / (n - 1)
    b = '<line x1="120" y1="118" x2="1080" y2="118" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % C["step"]
    b += '<line class="fl" x1="120" y1="118" x2="1080" y2="118" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % C["teal"]
    for i, (ver, name, sub) in enumerate(phases):
        x = 120 + i * step
        last = i == n - 1
        col = last_color if (last and last_color) else C["teal"]
        b += '<circle cx="%.1f" cy="118" r="%d" fill="%s" stroke="%s" stroke-width="4"%s/>' % (x, 13 if last else 10, C["bg0"], col, ' class="p"' if last else "")
        b += t(x, 84, ver, 18, col, 700, "middle", True)
        b += t(x, 168, name, 19, C["text"], 700, "middle")
        wr, nl = wrap_text(x, 194, sub, 20, 15, C["muted"], line=20, anchor="middle")
        b += wr
    return svg(1200, 300, b, title)


def pqrs_versions(lang):
    return timeline(VERSIONS[lang]["phases"], VERSIONS[lang]["title"], C["teal"])


WIFI_PIPE = {
    "en": {
        "title": "WiFi Tunja Smart Predictor pipeline",
        "a": (("Generator", "deterministic synthetic data"), ("Validate", "checks and deduplication"), ("Features", "prediction-time semantics"), ("Split", "chronological train, validation, test")),
        "b": (("Pipeline", "preprocessing fitted on train only"), ("Candidates", "5 classifiers, 2 regressors"), ("Selection", "F1 for HIGH, MAE for regression"), ("Artifacts", "models, metadata, fingerprints")),
        "c": (("FastAPI :8000", "predict, scenarios, experiments"), ("Assistant :8001", "deterministic, English and Spanish"), ("Streamlit :8501", "dashboard with 12 sections"), ("Governance", "gates, policies, audit trail")),
        "d": "Official MinTIC fixed-internet snapshot: descriptive analytics, kept separate from the synthetic models",
    },
    "es": {
        "title": "Pipeline de WiFi Tunja Smart Predictor",
        "a": (("Generador", "datos sintéticos deterministas"), ("Validación", "controles y deduplicación"), ("Features", "semántica de tiempo de predicción"), ("Partición", "entrenamiento, validación y prueba cronológicos")),
        "b": (("Pipeline", "preprocesamiento ajustado solo en train"), ("Candidatos", "5 clasificadores, 2 regresores"), ("Selección", "F1 para HIGH, MAE en regresión"), ("Artefactos", "modelos, metadatos, huellas")),
        "c": (("FastAPI :8000", "predicción, escenarios, experimentos"), ("Asistente :8001", "determinista, español e inglés"), ("Streamlit :8501", "dashboard con 12 secciones"), ("Gobernanza", "compuertas, políticas, auditoría")),
        "d": "Snapshot oficial de internet fijo de MinTIC: analítica descriptiva, separada de los modelos sintéticos",
    },
}


def wifi_pipeline(lang):
    s = WIFI_PIPE[lang]
    xs = [40 + i * 290 for i in range(4)]
    b = ""
    for i, (n_, sub) in enumerate(s["a"]):
        b += node(xs[i], 24, 235, 96, n_, sub, C["teal"], sub_w=26)
        if i < 3:
            b += elbow([(xs[i] + 237, 72), (xs[i] + 288, 72)])
    b += elbow([(xs[3] + 117, 120), (xs[3] + 117, 168)])
    rxs = list(reversed(xs))
    for i, (n_, sub) in enumerate(s["b"]):
        b += node(rxs[i], 168, 235, 96, n_, sub, C["sky"], sub_w=26)
        if i < 3:
            b += elbow([(rxs[i] - 2, 216), (rxs[i + 1] + 237, 216)], C["sky"])
    ax = xs[0] + 117
    b += elbow([(ax, 264), (ax, 304)], C["amber"], True, False)
    b += '<line class="fl" x1="%d" y1="304" x2="%d" y2="304" stroke="%s" stroke-width="2.2"/>' % (xs[0] + 117, xs[3] + 117, C["amber"])
    for i, (n_, sub) in enumerate(s["c"]):
        cx = xs[i] + 117
        b += elbow([(cx, 304), (cx, 342)], C["amber"])
        b += node(xs[i], 344, 235, 96, n_, sub, C["amber"], sub_w=26)
    b += '<rect x="40" y="466" width="1085" height="64" rx="14" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="7 7"/>' % C["violet"]
    wr, nl = wrap_text(582, 504, s["d"], 130, 17, C["muted"], anchor="middle", weight=600)
    b += wr
    return svg(1200, 552, b, s["title"])


WIFI_EVO = {
    "en": {
        "title": "WiFi Tunja Smart Predictor evolution",
        "phases": (
            ("V3", "Scenarios", "scenario builder, deterministic assistant, observability"),
            ("V4", "Traceability", "prediction traceability, artifact fingerprints, diagnostics"),
            ("V5", "Deployment", "one-command Docker Compose and smoke checks"),
            ("V6", "Planning", "capacity, what-if, optimization, sensitivity"),
            ("V7", "Official data", "MinTIC snapshots, exports, quality, provider shares"),
            ("V8.12", "Experiments", "orchestration, gates, policies, audit, offline verification"),
        ),
    },
    "es": {
        "title": "Evolución de WiFi Tunja Smart Predictor",
        "phases": (
            ("V3", "Escenarios", "constructor de escenarios, asistente determinista, observabilidad"),
            ("V4", "Trazabilidad", "trazabilidad de predicciones, huellas de artefactos, diagnóstico"),
            ("V5", "Despliegue", "Docker Compose en un comando y pruebas de humo"),
            ("V6", "Planeación", "capacidad, what-if, optimización, sensibilidad"),
            ("V7", "Datos oficiales", "snapshots MinTIC, exportes, calidad, cuotas de proveedores"),
            ("V8.12", "Experimentos", "orquestación, compuertas, políticas, auditoría, verificación"),
        ),
    },
}


def wifi_evolution(lang):
    return timeline(WIFI_EVO[lang]["phases"], WIFI_EVO[lang]["title"], C["amber"])
