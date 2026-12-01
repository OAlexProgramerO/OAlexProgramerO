from svgkit import C, t
from flowkit import Flow, tr


def listbox(f, x, y, w, title, items, color, icon):
    h = 58 + len(items) * 34 + 10
    f.bg.append('<rect x="%d" y="%d" width="%d" height="%d" rx="16" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, C["panel"], color))
    f.fg.append(t(x + 22, y + 36, title, 19, C["text"], 700))
    for i, it in enumerate(items):
        yy = y + 78 + i * 34
        if icon == "check":
            f.fg.append('<path d="M%d %d l5 6 l10 -12" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (x + 24, yy - 6, color))
        else:
            f.fg.append('<g stroke="%s" stroke-width="3" stroke-linecap="round"><line x1="%d" y1="%d" x2="%d" y2="%d"/><line x1="%d" y1="%d" x2="%d" y2="%d"/></g>' % (color, x + 24, yy - 14, x + 38, yy, x + 38, yy - 14, x + 24, yy))
        f.fg.append(t(x + 52, yy, it, 17, C["text"] if icon == "check" else C["muted"], 400))
    return h


def data_model(lang):
    f = Flow(1200, 650, tr(lang, "PQRS Flow conceptual data model", "Modelo de datos conceptual de PQRS Flow"))
    f.group(24, 50, 706, 440, tr(lang, "REQUEST DOMAIN", "DOMINIO DE SOLICITUDES"), C["sky"])
    f.group(748, 50, 428, 440, tr(lang, "STAFF AND SECURITY", "PERSONAL Y SEGURIDAD"), C["teal"])
    f.group(24, 508, 1152, 124, tr(lang, "CONFIGURATION", "CONFIGURACIÓN"), C["amber"])
    f.node("counters", 50, 96, 190, tr(lang, "Case counters", "Contadores de caso"), tr(lang, "one per year, atomic", "uno por año, atómico"), color=C["sky"])
    f.node("req", 270, 176, 200, tr(lang, "Requests", "Solicitudes"), tr(lang, "case number, type, status, requester", "número de caso, tipo, estado, solicitante"), color=C["sky"])
    f.node("audit", 520, 96, 190, tr(lang, "Status audit", "Auditoría de estados"), tr(lang, "append-only, never public", "solo escritura, nunca pública"), color=C["sky"])
    f.node("att", 520, 216, 190, tr(lang, "Attachments", "Adjuntos"), tr(lang, "public or internal", "públicos o internos"), color=C["sky"])
    f.node("rep", 520, 336, 190, tr(lang, "Replies and notes", "Respuestas y notas"), tr(lang, "internal or published", "internas o publicadas"), color=C["sky"])
    f.node("snap", 270, 346, 200, tr(lang, "Deadline snapshot", "Plazo registrado"), tr(lang, "rule version, due date, holidays", "versión de la regla, vencimiento, festivos"), color=C["sky"])
    f.node("out", 50, 346, 190, tr(lang, "Email outbox", "Bandeja de correo"), tr(lang, "queued in the same transaction", "encolada en la misma transacción"), color=C["sky"])
    f.node("staff", 768, 96, 180, tr(lang, "Staff accounts", "Cuentas del personal"), tr(lang, "role and active flag", "rol y estado activo"))
    f.node("sess", 986, 96, 180, tr(lang, "Sessions", "Sesiones"), tr(lang, "token hash, idle and absolute expiry", "hash del token, vencimiento por inactividad y absoluto"))
    f.node("acct", 768, 236, 180, tr(lang, "Account audit", "Auditoría de cuentas"), tr(lang, "roles, passwords, sessions", "roles, contraseñas, sesiones"))
    f.node("mfa", 986, 236, 180, tr(lang, "MFA", "MFA"), tr(lang, "TOTP and one-time recovery codes", "TOTP y códigos de recuperación de un solo uso"))
    f.node("sec", 768, 376, 180, tr(lang, "Security events", "Eventos de seguridad"), tr(lang, "explorer for administrators", "explorador para administradores"))
    f.node("lim", 986, 376, 180, tr(lang, "Login limits", "Límites de acceso"), tr(lang, "per address and per account, in memory", "por dirección y por cuenta, en memoria"), dashed=True)
    f.node("rules", 60, 546, 330, tr(lang, "Deadline rules", "Reglas de plazo"), tr(lang, "business days per request type", "días hábiles por tipo de solicitud"), color=C["amber"])
    f.node("hol", 420, 546, 330, tr(lang, "Holidays", "Festivos"), tr(lang, "explicit calendar kept by administrators", "calendario explícito mantenido por administradores"), color=C["amber"])
    f.node("mig", 780, 546, 370, tr(lang, "Versioned migrations", "Migraciones versionadas"), tr(lang, "numbered SQL files, one transaction each", "archivos SQL numerados, una transacción cada uno"), color=C["amber"])
    f.link("counters", "req", tr(lang, "next number", "siguiente número"), C["sky"], fb=0.25)
    f.link("req", "audit", tr(lang, "every change", "cada cambio"), C["sky"], fa=0.3)
    f.link("req", "att", None, C["sky"])
    f.link("req", "rep", None, C["sky"], fa=0.85)
    f.link("req", "snap", tr(lang, "at filing", "al radicar"), C["sky"])
    f.link("req", "out", None, C["sky"], sides=("l", "t"), fa=0.75)
    f.link("staff", "sess", None)
    f.link("staff", "mfa", None, sides=("r", "l"))
    f.link("staff", "acct", None)
    f.link("rules", "snap", tr(lang, "copied", "copiada"), C["amber"], dashed=True, sides=("t", "b"))
    f.link("hol", "snap", None, C["amber"], dashed=True, sides=("t", "b"), fa=0.15)
    f.link("audit", "staff", tr(lang, "actor", "actor"), C["violet"], dashed=True, sides=("r", "l"))
    return f.render()


def auth_flow(lang):
    f = Flow(1200, 540, tr(lang, "PQRS Flow staff authentication and session flow", "Flujo de autenticación y sesión del personal de PQRS Flow"))
    f.group(14, 44, 1172, 200, tr(lang, "SIGN IN", "INICIO DE SESIÓN"), C["teal"])
    f.group(14, 270, 1172, 200, tr(lang, "SESSION", "SESIÓN"), C["sky"])
    xs = [30, 330, 630, 930]
    f.node("a", xs[0], 92, 240, tr(lang, "Credentials", "Credenciales"), tr(lang, "email and password, over HTTPS in production", "correo y contraseña, por HTTPS en producción"))
    f.node("b", xs[1], 92, 240, tr(lang, "Rate limits", "Límites de intentos"), tr(lang, "10 per address and 5 per account in each 15 minute window", "10 por dirección y 5 por cuenta en cada ventana de 15 minutos"))
    f.node("c", xs[2], 92, 240, tr(lang, "Password check", "Verificación de contraseña"), tr(lang, "scrypt hash; one error for wrong, unknown or deactivated", "hash scrypt; un solo error para incorrecta, inexistente o desactivada"))
    f.node("d", xs[3], 92, 240, tr(lang, "Second factor", "Segundo factor"), tr(lang, "TOTP code or a one-time recovery code", "código TOTP o un código de recuperación de un solo uso"))
    f.node("e", xs[3], 318, 240, tr(lang, "Session", "Sesión"), tr(lang, "random token in the cookie; only its hash is stored; rotated at login", "token aleatorio en la cookie; solo se guarda su hash; se rota al iniciar"), color=C["sky"])
    f.node("g", xs[2], 318, 240, tr(lang, "Cookie", "Cookie"), tr(lang, "__Host- prefix, HttpOnly, SameSite=Strict, Secure in production", "prefijo __Host-, HttpOnly, SameSite=Strict, Secure en producción"), color=C["sky"])
    f.node("h", xs[1], 318, 240, tr(lang, "CSRF check", "Verificación CSRF"), tr(lang, "HMAC of the session token on every request that changes data", "HMAC del token de sesión en cada solicitud que cambia datos"), color=C["sky"])
    f.node("i", xs[0], 318, 240, tr(lang, "Lifetime", "Vigencia"), tr(lang, "30 min idle and 8 h absolute by default; revoke one or all", "30 min de inactividad y 8 h absolutas por defecto; revocar una o todas"), color=C["sky"])
    f.link("a", "b")
    f.link("b", "c")
    f.link("c", "d")
    f.link("d", "e", None, C["sky"])
    f.link("e", "g", None, C["sky"])
    f.link("g", "h", None, C["sky"])
    f.link("h", "i", None, C["sky"])
    f.text(600, 508, tr(lang, "Account and security events are recorded with the request id, never with passwords, tokens or hashes.", "Los eventos de cuenta y seguridad se registran con el id de solicitud, nunca con contraseñas, tokens ni hashes."), 16, C["muted"], 600, "middle")
    return f.render()


def status_workflow(lang):
    f = Flow(1200, 600, tr(lang, "PQRS Flow status workflow, transaction and deadlines", "Flujo de estados, transacción y plazos de PQRS Flow"))
    f.group(14, 40, 1172, 150, tr(lang, "WORKFLOW", "FLUJO DE ESTADOS"), C["teal"])
    f.node("s1", 50, 86, 230, tr(lang, "Filed", "Radicada"), tr(lang, "case number and deadline recorded", "número de caso y plazo registrados"))
    f.node("s2", 340, 86, 230, tr(lang, "In progress", "En proceso"), tr(lang, "worked by staff", "trabajada por el personal"))
    f.node("s3", 630, 86, 230, tr(lang, "Answered", "Respondida"), tr(lang, "official response ready", "respuesta oficial lista"))
    f.node("s4", 920, 86, 230, tr(lang, "Closed", "Cerrada"), tr(lang, "final: no further changes", "final: sin más cambios"), color=C["amber"], dashed=True)
    f.link("s1", "s2")
    f.link("s2", "s3")
    f.link("s3", "s4", None, C["amber"])
    f.group(14, 214, 1172, 178, tr(lang, "EVERY STATUS CHANGE IS ONE TRANSACTION", "CADA CAMBIO DE ESTADO ES UNA TRANSACCIÓN"), C["sky"])
    xs = [40, 266, 492, 718, 944]
    steps = (
        ("BEGIN IMMEDIATE", tr(lang, "takes the write lock", "toma el bloqueo de escritura")),
        (tr(lang, "Read", "Leer"), tr(lang, "current status", "estado actual")),
        (tr(lang, "Validate", "Validar"), tr(lang, "allowed transition", "transición permitida")),
        (tr(lang, "Write", "Escribir"), tr(lang, "new status and audit row", "nuevo estado y fila de auditoría")),
        ("COMMIT", tr(lang, "or roll back everything", "o deshacer todo")),
    )
    for i, (a, b) in enumerate(steps):
        f.node("t%d" % i, xs[i], 262, 206, a, b, color=C["sky"], tsize=16)
        if i:
            f.link("t%d" % (i - 1), "t%d" % i, None, C["sky"])
    f.text(600, 380, tr(lang, "Triggers reject any UPDATE or DELETE on the audit table; a second editor of the same request gets a conflict.", "Los triggers rechazan cualquier UPDATE o DELETE sobre la tabla de auditoría; quien edite la misma solicitud al mismo tiempo recibe un conflicto."), 15, C["muted"], 600, "middle")
    f.group(14, 412, 1172, 176, tr(lang, "DEADLINE STATES", "ESTADOS DEL PLAZO"), C["amber"])
    x = 44
    for label, col in ((tr(lang, "On track", "En plazo"), C["sky"]), (tr(lang, "Approaching", "Por vencer"), C["amber"]), (tr(lang, "Overdue", "Vencido"), C["rose"]), (tr(lang, "Completed", "Completado"), C["green"]), (tr(lang, "Unavailable", "No disponible"), C["dim"])):
        x += f.pill(x, 452, label, col, 16) + 14
    f.text(44, 520, tr(lang, "Business days are counted in UTC: the filing date is day zero, and weekends and configured holidays are skipped.", "Los días hábiles se cuentan en UTC: la fecha de radicación es el día cero y se omiten fines de semana y festivos configurados."), 16, C["text"], 400)
    f.text(44, 548, tr(lang, "The five business day warning is an operational alert, not a legal rule.", "La alerta de cinco días hábiles es un aviso operativo, no una regla legal."), 16, C["muted"], 400)
    return f.render()


def email_outbox(lang):
    f = Flow(1200, 540, tr(lang, "PQRS Flow transactional email outbox", "Bandeja de correo transaccional de PQRS Flow"))
    f.node("a", 40, 60, 240, tr(lang, "Trigger", "Disparador"), tr(lang, "request filed or response published", "solicitud radicada o respuesta publicada"))
    f.node("b", 320, 60, 240, tr(lang, "Queue row", "Fila en cola"), tr(lang, "saved in the same transaction as the change", "guardada en la misma transacción del cambio"))
    f.node("c", 600, 60, 270, tr(lang, "Outbox worker", "Worker de la bandeja"), tr(lang, "polls the queue and claims rows with fencing tokens", "consulta la cola y reclama filas con tokens de cerco"), color=C["sky"])
    f.node("d", 910, 60, 250, tr(lang, "SMTP send", "Envío SMTP"), tr(lang, "only when SMTP is enabled", "solo si SMTP está activo"), color=C["sky"])
    f.link("a", "b")
    f.link("b", "c")
    f.link("c", "d", None, C["sky"])
    f.node("h", 300, 320, 270, tr(lang, "Permanent failure", "Falla permanente"), tr(lang, "rejected for good: stop retrying", "rechazado: se dejan los reintentos"), color=C["rose"])
    f.node("g", 620, 320, 270, tr(lang, "Transient failure", "Falla transitoria"), tr(lang, "temporary problem: try again later", "problema temporal: reintentar después"), color=C["amber"])
    f.node("s", 915, 320, 240, tr(lang, "Accepted", "Aceptado"), tr(lang, "marked as sent", "marcado como enviado"), color=C["green"])
    dcx = f.nodes["d"].cx
    f.link("d", "s", tr(lang, "accepted", "aceptado"), C["green"], pts=[(dcx, f.nodes["d"].bottom), (dcx, 320)], lab=(dcx, 262))
    f.link("d", "g", tr(lang, "temporary error", "error temporal"), C["amber"], pts=[(dcx, 262), (755, 262), (755, 320)], lab=(900, 262))
    f.link("d", "h", tr(lang, "rejected", "rechazado"), C["rose"], pts=[(755, 262), (435, 262), (435, 320)], lab=(595, 262))
    f.link("g", "c", tr(lang, "retry with bounded backoff", "reintento con espera acotada"), C["amber"], pts=[(660, 320), (660, f.nodes["c"].bottom)], lab=(660, 214), dashed=True)
    f.text(600, 470, tr(lang, "Delivery is at-least-once: a crash right after SMTP accepts a message can resend it.", "La entrega es al-menos-una-vez: una caída justo después de que SMTP acepta un mensaje puede reenviarlo."), 16, C["text"], 600, "middle")
    f.text(600, 498, tr(lang, "Email problems never decide whether a request or a response is saved.", "Los problemas de correo nunca deciden si una solicitud o una respuesta se guarda."), 16, C["muted"], 400, "middle")
    return f.render()


def quality_gates(lang):
    f = Flow(1200, 520, tr(lang, "PQRS Flow quality gates", "Compuertas de calidad de PQRS Flow"))
    f.group(14, 44, 1172, 196, tr(lang, "BEFORE PUSH AND IN CI", "ANTES DEL PUSH Y EN CI"), C["teal"])
    f.group(14, 266, 1172, 196, tr(lang, "PROOF IN A REAL BROWSER AND ON EVERY RUNTIME", "PRUEBA EN UN NAVEGADOR REAL Y EN CADA RUNTIME"), C["sky"])
    xs = [30, 330, 630, 930]
    f.node("a", xs[0], 94, 240, tr(lang, "Pre-push hook", "Hook de pre-push"), tr(lang, "runs the same checks as CI", "ejecuta las mismas comprobaciones que CI"))
    f.node("b", xs[1], 94, 240, "ESLint", tr(lang, "finds code problems", "encuentra problemas de código"))
    f.node("c", xs[2], 94, 240, "Prettier", tr(lang, "format check on the whole repo", "revisión de formato en todo el repositorio"))
    f.node("d", xs[3], 94, 240, "node:test", tr(lang, "unit, integration, API, auth and audit suites", "suites unitarias, de integración, API, autenticación y auditoría"))
    f.node("e", xs[3], 316, 240, tr(lang, "Coverage", "Cobertura"), tr(lang, "report with Node's built-in tooling", "reporte con las herramientas nativas de Node"), color=C["sky"])
    f.node("g", xs[2], 316, 240, "Playwright", tr(lang, "submission, lookup and staff login", "radicación, consulta e inicio de sesión del personal"), color=C["sky"])
    f.node("h", xs[1], 316, 240, "axe-core", tr(lang, "accessibility on critical screens", "accesibilidad en pantallas críticas"), color=C["sky"])
    f.node("i", xs[0], 316, 240, tr(lang, "CI matrix", "Matriz de CI"), tr(lang, "Node 22 and 24 on every push", "Node 22 y 24 en cada push"), color=C["sky"])
    for a, b in (("a", "b"), ("b", "c"), ("c", "d")):
        f.link(a, b)
    f.link("d", "e", None, C["sky"])
    for a, b in (("e", "g"), ("g", "h"), ("h", "i")):
        f.link(a, b, None, C["sky"])
    f.text(600, 492, tr(lang, "npm run check runs lint, format check and tests in sequence. Shutdown-signal tests run on Linux in CI.", "npm run check ejecuta lint, formato y pruebas en secuencia. Las pruebas de señales de cierre corren en Linux en CI."), 16, C["muted"], 600, "middle")
    return f.render()


def deployment(lang):
    f = Flow(1200, 700, tr(lang, "PQRS Flow container deployment, backup and restore", "Despliegue en contenedor, respaldo y restauración de PQRS Flow"))
    f.group(14, 40, 1172, 270, tr(lang, "RUNTIME", "EJECUCIÓN"), C["teal"])
    f.node("up", 40, 84, 210, tr(lang, "Compose up", "Compose up"), "docker compose up --build -d")
    f.node("app", 300, 84, 280, tr(lang, "App container", "Contenedor de la app"), tr(lang, "non-root UID 10001, production dependencies only, HTTP health check", "UID 10001 sin root, solo dependencias de producción, chequeo de salud HTTP"), color=C["sky"])
    f.node("env", 300, 214, 280, tr(lang, "Environment", "Entorno"), tr(lang, "SMTP, CORS and secrets come from variables, never from the image", "SMTP, CORS y secretos vienen de variables, nunca de la imagen"), dashed=True, color=C["amber"])
    f.node("lo", 640, 214, 230, tr(lang, "Loopback only", "Solo loopback"), tr(lang, "binds 127.0.0.1:3000 by default", "escucha en 127.0.0.1:3000 por defecto"))
    f.node("v1", 920, 76, 240, tr(lang, "Volume: database", "Volumen: base de datos"), "pqrs_flow_database", color=C["violet"])
    f.node("v2", 920, 190, 240, tr(lang, "Volume: attachments", "Volumen: adjuntos"), "pqrs_flow_attachments", color=C["violet"])
    f.link("up", "app")
    f.link("app", "lo", None, C["sky"], sides=("r", "l"), fa=0.85)
    f.link("env", "app", None, C["amber"], dashed=True, sides=("t", "b"))
    f.link("app", "v1", None, C["violet"], pts=[(580, 104), (920, 104)])
    f.link("app", "v2", None, C["violet"], pts=[(580, 138), (900, 138), (900, 227), (920, 227)])
    f.group(14, 334, 1172, 344, tr(lang, "BACKUP AND RESTORE (APPLICATION STOPPED)", "RESPALDO Y RESTAURACIÓN (APLICACIÓN DETENIDA)"), C["amber"])
    f.node("b1", 40, 380, 200, tr(lang, "Stop", "Detener"), "docker compose stop", color=C["amber"])
    f.node("b2", 290, 380, 340, tr(lang, "Backup", "Respaldo"), tr(lang, "npm run db:backup copies the database and attachments with a SHA-256 manifest", "npm run db:backup copia la base y los adjuntos con un manifiesto SHA-256"), color=C["amber"])
    f.node("b3", 680, 380, 200, tr(lang, "Start", "Iniciar"), "docker compose start", color=C["amber"])
    f.node("r1", 40, 524, 200, tr(lang, "Stop", "Detener"), "docker compose stop", color=C["amber"])
    f.node("r2", 290, 524, 340, tr(lang, "Restore", "Restaurar"), tr(lang, "npm run db:restore validates checksums and SQLite integrity before replacing data", "npm run db:restore valida checksums e integridad de SQLite antes de reemplazar datos"), color=C["amber"])
    f.node("r3", 680, 524, 200, tr(lang, "Start", "Iniciar"), "docker compose start", color=C["amber"])
    f.node("kv", 930, 380, 230, tr(lang, "Keep the volumes", "Conserva los volúmenes"), tr(lang, "compose down keeps data; down --volumes deletes it", "compose down conserva los datos; down --volumes los borra"), dashed=True, color=C["rose"])
    for a, b in (("b1", "b2"), ("b2", "b3"), ("r1", "r2"), ("r2", "r3")):
        f.link(a, b, None, C["amber"])
    f.text(600, 664, tr(lang, "One application instance per SQLite volume: do not scale replicas against the same database.", "Una instancia de la aplicación por volumen SQLite: no escales réplicas sobre la misma base."), 16, C["muted"], 600, "middle")
    return f.render()


def privacy(lang):
    f = Flow(1200, 640, tr(lang, "PQRS Flow public lookup privacy model", "Modelo de privacidad de la consulta pública de PQRS Flow"))
    f.node("in", 30, 210, 250, tr(lang, "Citizen supplies", "La ciudadanía aporta"), tr(lang, "the case number and the original requester email", "el número de caso y el correo original del solicitante"), color=C["sky"])
    f.node("svc", 330, 150, 300, tr(lang, "Lookup service", "Servicio de consulta"), tr(lang, "both must match; a wrong email and an unknown case return the same 404", "ambos deben coincidir; un correo incorrecto y un caso inexistente devuelven el mismo 404"), tag="PUBLIC")
    f.node("lim", 330, 360, 300, tr(lang, "Rate limited", "Con límite de intentos"), tr(lang, "8 tries per case number every 15 minutes, plus per-address limits", "8 intentos por número de caso cada 15 minutos, más límites por dirección"), dashed=True, color=C["amber"])
    f.link("in", "svc", None, C["sky"])
    f.link("lim", "svc", None, C["amber"], dashed=True, sides=("t", "b"))
    h1 = listbox(f, 690, 40, 480, tr(lang, "Visible to the citizen", "Visible para la ciudadanía"), [tr(lang, "Status, request type and dates", "Estado, tipo de solicitud y fechas"), tr(lang, "Published official response", "Respuesta oficial publicada"), tr(lang, "Public activity timeline", "Línea de tiempo pública"), tr(lang, "Public attachments, after the email check", "Adjuntos públicos, tras verificar el correo")], C["green"], "check")
    h2 = listbox(f, 690, 300, 480, tr(lang, "Never exposed", "Nunca se expone"), [tr(lang, "Internal notes and draft responses", "Notas internas y borradores"), tr(lang, "Assignments and staff identities", "Asignaciones e identidades del personal"), tr(lang, "Staff deadline data", "Datos de plazos del personal"), tr(lang, "Internal audit metadata and attachments", "Metadatos de auditoría y adjuntos internos")], C["rose"], "cross")
    f.link("svc", "svc", None)
    f.edges.pop()
    f.edges.append('<path class="fl" d="M630 214 L660 214 L660 130 L688 130" stroke="%s" stroke-width="2.2" fill="none" marker-end="url(#arr)"/>' % C["green"])
    f.edges.append('<path d="M630 250 L660 250 L660 390 L688 390" stroke="%s" stroke-width="2.2" fill="none" stroke-dasharray="5 6" marker-end="url(#arr)"/>' % C["rose"])
    f.labels.append(t(660, 190, tr(lang, "returned", "se devuelve"), 13, C["green"], 700, "middle", True))
    f.labels.append(t(660, 330, tr(lang, "filtered out", "se filtra"), 13, C["rose"], 700, "middle", True))
    f.text(600, 560, tr(lang, "The case number leaves the address bar after the page reads it, the email never travels in a URL,", "El número de caso sale de la barra de direcciones después de leerlo, el correo nunca viaja en una URL"), 15, C["muted"], 600, "middle")
    f.text(600, 584, tr(lang, "and Referrer-Policy: no-referrer stops links from leaking either value.", "y Referrer-Policy: no-referrer evita que los enlaces filtren cualquiera de los dos."), 15, C["muted"], 600, "middle")
    return f.render()


ALL = {
    "pqrs-data-model": data_model,
    "pqrs-auth-flow": auth_flow,
    "pqrs-status": status_workflow,
    "pqrs-outbox": email_outbox,
    "pqrs-quality": quality_gates,
    "pqrs-deployment": deployment,
    "pqrs-privacy": privacy,
}
