from svgkit import C, t
from flowkit import Flow, tr


def seg(f, x, y, w, h, title, sub, color, dashed=False):
    dash = ' stroke-dasharray="6 6"' if dashed else ""
    f.bg.append('<rect x="%d" y="%d" width="%d" height="%d" rx="12" fill="%s" fill-opacity=".14" stroke="%s" stroke-width="2"%s/>' % (x, y, w, h, color, color, dash))
    f.fg.append(t(x + w / 2.0, y + h / 2.0 - 2, title, 17, C["text"], 700, "middle"))
    if sub:
        f.fg.append(t(x + w / 2.0, y + h / 2.0 + 20, sub, 14, C["muted"], 400, "middle"))


def leakage(lang):
    f = Flow(1200, 540, tr(lang, "WiFi Tunja Smart Predictor leakage guard", "Control de fuga de datos de WiFi Tunja Smart Predictor"))
    f.fg.append(t(40, 52, tr(lang, "WHAT THE MODEL MAY SEE", "LO QUE EL MODELO PUEDE VER"), 13, C["teal"], 700, mono=True, extra='letter-spacing="3"'))
    seg(f, 40, 90, 360, 84, tr(lang, "Historical connection features", "Features históricas de conexión"), tr(lang, "refer to earlier hours only", "se refieren solo a horas anteriores"), C["sky"])
    seg(f, 400, 90, 250, 84, tr(lang, "Network snapshot", "Snapshot de red"), tr(lang, "summarizes the preceding period", "resume el periodo previo"), C["teal"])
    f.fg.append('<line x1="676" y1="70" x2="676" y2="196" stroke="%s" stroke-width="3" stroke-dasharray="4 5"/>' % C["amber"])
    f.fg.append(t(676, 62, tr(lang, "PREDICTION TIME  t", "MOMENTO DE PREDICCIÓN  t"), 14, C["amber"], 800, "middle", True))
    f.fg.append(t(676, 218, tr(lang, "the row timestamp", "la marca de tiempo de la fila"), 14, C["muted"], 400, "middle"))
    seg(f, 702, 90, 458, 84, tr(lang, "Targets: demand_level, connections_next_hour", "Objetivos: demand_level, connections_next_hour"), tr(lang, "never model inputs, never used by preprocessing", "nunca son entradas del modelo ni del preprocesamiento"), C["rose"], True)
    f.fg.append(t(40, 292, tr(lang, "CHRONOLOGICAL SPLIT: EARLIER DATA TRAINS, LATER DATA EVALUATES", "PARTICIÓN CRONOLÓGICA: LO ANTERIOR ENTRENA, LO POSTERIOR EVALÚA"), 13, C["teal"], 700, mono=True, extra='letter-spacing="3"'))
    seg(f, 40, 312, 580, 70, tr(lang, "Train", "Entrenamiento"), None, C["sky"])
    seg(f, 620, 312, 280, 70, tr(lang, "Validation", "Validación"), None, C["amber"])
    seg(f, 900, 312, 260, 70, tr(lang, "Test", "Prueba"), None, C["rose"])
    f.text(330, 418, tr(lang, "imputers, encoders and scalers learn here only", "imputadores, codificadores y escaladores aprenden solo aquí"), 15, C["muted"], 400, "middle", wrap=44, line=20)
    f.text(760, 418, tr(lang, "model selection and interval calibration", "selección de modelo y calibración del intervalo"), 15, C["muted"], 400, "middle", wrap=26, line=20)
    f.text(1030, 418, tr(lang, "reported once, never used to select", "se reporta una vez, nunca selecciona"), 15, C["muted"], 400, "middle", wrap=24, line=20)
    f.text(600, 502, tr(lang, "Later data can never influence earlier training.", "Los datos posteriores nunca pueden influir en un entrenamiento anterior."), 18, C["text"], 700, "middle")
    return f.render()


def models(lang):
    f = Flow(1200, 660, tr(lang, "WiFi Tunja Smart Predictor model selection", "Selección de modelos de WiFi Tunja Smart Predictor"))
    f.group(244, 40, 940, 190, tr(lang, "CLASSIFICATION: demand_level LOW OR HIGH", "CLASIFICACIÓN: demand_level LOW O HIGH"), C["sky"])
    f.group(244, 250, 940, 270, tr(lang, "REGRESSION: connections_next_hour", "REGRESIÓN: connections_next_hour"), C["teal"])
    f.node("split", 24, 230, 190, tr(lang, "Chronological split", "Partición cronológica"), tr(lang, "same periods for both models", "mismos periodos para ambos modelos"), color=C["amber"])
    f.node("cc", 270, 90, 260, tr(lang, "Five baselines", "Cinco baselines"), tr(lang, "scikit-learn candidates compared on validation", "candidatos de scikit-learn comparados en validación"), color=C["sky"])
    f.node("sc", 580, 90, 270, tr(lang, "Select", "Seleccionar"), tr(lang, "highest validation F1 for the HIGH class", "mayor F1 de validación para la clase HIGH"), color=C["sky"])
    f.node("ac", 900, 90, 260, tr(lang, "Classifier artifact", "Artefacto del clasificador"), tr(lang, "pipeline, metadata, fingerprint", "pipeline, metadatos, huella"), color=C["sky"])
    f.node("cr", 270, 300, 260, tr(lang, "Two candidates", "Dos candidatos"), tr(lang, "regression models compared on validation", "modelos de regresión comparados en validación"))
    f.node("sr", 580, 300, 270, tr(lang, "Select", "Seleccionar"), tr(lang, "lowest validation MAE", "menor MAE de validación"))
    f.node("ar", 900, 300, 260, tr(lang, "Regressor artifact", "Artefacto del regresor"), tr(lang, "pipeline, metadata, fingerprint", "pipeline, metadatos, huella"))
    f.node("cf", 580, 420, 270, tr(lang, "Split conformal", "Conformal dividido"), tr(lang, "interval calibrated from validation residuals", "intervalo calibrado con residuos de validación"), color=C["violet"], tsize=17)
    f.link("split", "cc", None, C["amber"], sides=("r", "l"))
    f.link("split", "cr", None, C["amber"], sides=("r", "l"))
    f.link("cc", "sc", None, C["sky"])
    f.link("sc", "ac", None, C["sky"])
    f.link("cr", "sr")
    f.link("sr", "ar")
    f.link("sr", "cf", None, C["violet"], sides=("b", "t"))
    f.link("cf", "ar", None, C["violet"], sides=("r", "b"))
    f.node("rep", 270, 560, 890, tr(lang, "Reported on the test period only", "Se reporta solo en el periodo de prueba"), tr(lang, "accuracy, precision, recall, F1 for HIGH, ROC-AUC and the confusion matrix; regression error and interval coverage. Test metrics never select a model.", "exactitud, precisión, recall, F1 para HIGH, ROC-AUC y matriz de confusión; error de regresión y cobertura del intervalo. Las métricas de prueba nunca seleccionan un modelo."), color=C["rose"], dashed=True, tsize=17)
    return f.render()


def assistant(lang):
    f = Flow(1200, 560, tr(lang, "WiFi Tunja Smart Predictor assistant", "Asistente de WiFi Tunja Smart Predictor"))
    f.node("m", 24, 200, 180, tr(lang, "User message", "Mensaje del usuario"), tr(lang, "English or Spanish", "español o inglés"))
    f.node("n", 234, 200, 190, tr(lang, "Normalize", "Normalizar"), tr(lang, "case and punctuation insensitive", "sin distinguir mayúsculas ni puntuación"))
    f.node("i", 454, 150, 240, tr(lang, "Intent routing", "Ruteo de intención"), tr(lang, "greeting, identity, capabilities, demand question, dashboard explanation, historical analysis", "saludo, identidad, capacidades, pregunta de demanda, explicación del dashboard, análisis histórico"), color=C["sky"])
    f.group(736, 40, 214, 450, tr(lang, "TOOLS", "HERRAMIENTAS"), C["amber"])
    f.node("t1", 746, 80, 194, tr(lang, "Scenario service", "Servicio de escenarios"), tr(lang, "zone and time aliases, follow-up reuse", "alias de zona y hora, reutiliza el contexto"), color=C["amber"], tsize=16)
    f.node("t2", 746, 216, 194, tr(lang, "Historical analysis", "Análisis histórico"), tr(lang, "zones, HIGH rates, peaks, monthly change", "zonas, tasas HIGH, picos, cambio mensual"), color=C["amber"], tsize=16)
    f.node("t3", 746, 352, 194, tr(lang, "Dashboard context", "Contexto del dashboard"), tr(lang, "sections, results, indicators, metrics", "secciones, resultados, indicadores, métricas"), color=C["amber"], tsize=16)
    f.node("r", 1020, 200, 156, tr(lang, "Reply", "Respuesta"), tr(lang, "deterministic, same language", "determinista, mismo idioma"), color=C["green"])
    f.link("m", "n")
    f.link("n", "i")
    for k in ("t1", "t2", "t3"):
        f.link("i", k, None, C["amber"])
        ty = f.nodes[k].cy
        f.link(k, "r", None, C["green"], pts=[(940, ty), (985, ty), (985, f.nodes["r"].cy), (1020, f.nodes["r"].cy)])
    x = 40
    for lab, col in ((tr(lang, "No LLM", "Sin LLM"), C["teal"]), (tr(lang, "No credentials needed", "Sin credenciales"), C["teal"]), (tr(lang, "Request id, no message logging", "Id de solicitud, sin registrar mensajes"), C["sky"])):
        x += f.pill(x, 516, lab, col, 14) + 12
    return f.render()


GOV = {
    "en": (
        ("V8.1", "Experiments", "synchronous runs of allowlisted synthetic candidates with lifecycle and provenance"),
        ("V8.2", "Comparison", "pairwise, compatibility checked, with metric directions"),
        ("V8.3", "Gates", "PASSED, FAILED or INCONCLUSIVE with criterion-level evidence"),
        ("V8.4", "Policies", "named profiles with immutable, reusable versions"),
        ("V8.5", "Policy runs", "immutable records with filtered history and comparison"),
        ("V8.6", "Audit events", "privacy-safe event and SHA-256 digest per evaluation"),
        ("V8.7", "Evidence export", "JSON or CSV downloads with a field allowlist"),
        ("V8.8", "Offline verifier", "manifest plus CLI: no app, network or database"),
        ("V8.9", "Verification history", "optional SQLite catalog with metadata only"),
        ("V8.10", "History summary", "grouped by status and file format"),
        ("V8.11", "CSV summary", "stable columns, aggregate metadata only"),
        ("V8.12", "History check", "CONSISTENT, INCONSISTENT or INDETERMINATE"),
    ),
    "es": (
        ("V8.1", "Experimentos", "ejecuciones síncronas de candidatos sintéticos permitidos, con ciclo de vida y procedencia"),
        ("V8.2", "Comparación", "por pares, con compatibilidad verificada y direcciones de métricas"),
        ("V8.3", "Compuertas", "PASSED, FAILED o INCONCLUSIVE con evidencia por criterio"),
        ("V8.4", "Políticas", "perfiles con nombre y versiones inmutables reutilizables"),
        ("V8.5", "Ejecuciones de política", "registros inmutables con historial filtrado y comparación"),
        ("V8.6", "Eventos de auditoría", "evento seguro para la privacidad y resumen SHA-256 por evaluación"),
        ("V8.7", "Exporte de evidencia", "descargas JSON o CSV con lista de campos permitidos"),
        ("V8.8", "Verificador sin conexión", "manifiesto más CLI: sin app, red ni base de datos"),
        ("V8.9", "Historial de verificación", "catálogo SQLite opcional solo con metadatos"),
        ("V8.10", "Resumen del historial", "agrupado por estado y formato de archivo"),
        ("V8.11", "Resumen CSV", "columnas estables, solo metadatos agregados"),
        ("V8.12", "Chequeo del historial", "CONSISTENT, INCONSISTENT o INDETERMINATE"),
    ),
}


def governance(lang):
    f = Flow(1200, 700, tr(lang, "WiFi Tunja Smart Predictor governance chain", "Cadena de gobernanza de WiFi Tunja Smart Predictor"))
    cols = [24, 326, 628, 930]
    ys = [60, 250, 440]
    data = GOV[lang]
    ids = []
    for i, (ver, name, sub) in enumerate(data):
        row, col = divmod(i, 4)
        x = cols[col] if row % 2 == 0 else cols[3 - col]
        color = C["amber"] if i == 11 else (C["sky"] if row == 1 else C["teal"])
        f.node("g%d" % i, x, ys[row], 246, name, sub, color=color, tag=ver, tsize=17)
        ids.append("g%d" % i)
    for i in range(11):
        f.link(ids[i], ids[i + 1], None, f.nodes[ids[i + 1]].color)
    f.text(600, 636, tr(lang, "VERIFIED, CONSISTENT and valid digests show local consistency only:", "VERIFIED, CONSISTENT y los resúmenes válidos muestran solo consistencia local:"), 16, C["text"], 700, "middle")
    f.text(600, 662, tr(lang, "they are not cryptographic authenticity and not tamper-proof storage.", "no son autenticidad criptográfica ni almacenamiento a prueba de alteraciones."), 16, C["muted"], 400, "middle")
    return f.render()


def official(lang):
    f = Flow(1200, 540, tr(lang, "WiFi Tunja Smart Predictor official data flow", "Flujo de datos oficiales de WiFi Tunja Smart Predictor"))
    f.node("src", 30, 60, 240, tr(lang, "MinTIC dataset", "Dataset de MinTIC"), tr(lang, "fixed-internet subscriptions, municipal granularity", "suscripciones de internet fijo, granularidad municipal"), color=C["violet"])
    f.node("ref", 300, 60, 290, tr(lang, "Refresh script", "Script de actualización"), "python scripts/refresh_official_data.py")
    f.node("val", 630, 60, 210, tr(lang, "Validate", "Validar"), tr(lang, "structure checks, provenance preserved", "controles de estructura, procedencia preservada"))
    f.node("snap", 880, 60, 290, tr(lang, "Local snapshot", "Snapshot local"), tr(lang, "dedicated volume; still available when the source is down", "volumen propio; sigue disponible si la fuente cae"), color=C["sky"])
    f.node("api", 900, 260, 270, tr(lang, "Main API", "API principal"), tr(lang, "reads the persisted snapshot", "lee el snapshot persistido"), color=C["sky"])
    f.node("pg", 610, 260, 240, tr(lang, "Dashboard page", "Página del dashboard"), "Real Connectivity Intelligence", color=C["sky"])
    f.node("an", 30, 235, 520, tr(lang, "Descriptive analytics", "Analítica descriptiva"), tr(lang, "provider shares and HHI, period comparison, data quality and coverage, CSV and JSON exports, refresh history", "cuotas de proveedores y HHI, comparación de periodos, calidad y cobertura de datos, exportes CSV y JSON, historial de actualizaciones"), color=C["sky"])
    for a, b in (("src", "ref"), ("ref", "val"), ("val", "snap")):
        f.link(a, b)
    f.link("snap", "api", None, C["sky"])
    f.link("api", "pg", None, C["sky"])
    f.link("pg", "an", None, C["sky"])
    f.node("dis", 30, 420, 1140, tr(lang, "Descriptive records only", "Solo registros descriptivos"), tr(lang, "not WiFi traffic, not congestion, not saturation and no neighborhood coverage; kept strictly separate from the synthetic models", "no son tráfico WiFi, ni congestión, ni saturación y no hay cobertura por barrio; se mantiene estrictamente separado de los modelos sintéticos"), color=C["amber"], dashed=True, tsize=17)
    return f.render()


def compose(lang):
    f = Flow(1200, 620, tr(lang, "WiFi Tunja Smart Predictor Compose services", "Servicios Compose de WiFi Tunja Smart Predictor"))
    f.text(600, 40, "docker compose up --build --wait --wait-timeout 900", 17, C["teal"], 700, "middle", True)
    f.node("init", 30, 80, 250, "runtime-init", tr(lang, "one-shot: generate the dataset, train both models, evaluate", "una sola vez: genera el dataset, entrena ambos modelos y evalúa"), color=C["amber"])
    f.node("vol", 330, 80, 500, tr(lang, "Compose-managed volumes", "Volúmenes gestionados por Compose"), tr(lang, "data, models and reports persist across restarts; down -v removes only this project's volumes", "datos, modelos y reportes persisten entre reinicios; down -v borra solo los volúmenes de este proyecto"), color=C["violet"])
    f.node("off", 880, 80, 290, tr(lang, "Official-data volume", "Volumen de datos oficiales"), tr(lang, "validated MinTIC snapshot", "snapshot validado de MinTIC"), color=C["violet"])
    f.node("api", 30, 300, 270, "API  :8000", tr(lang, "health check, predict, scenarios, experiments", "chequeo de salud, predicción, escenarios, experimentos"), color=C["sky"])
    f.node("as", 350, 300, 270, tr(lang, "Assistant  :8001", "Asistente  :8001"), tr(lang, "deterministic assistant API", "API de asistente determinista"), color=C["sky"])
    f.node("db", 670, 300, 270, tr(lang, "Dashboard  :8501", "Dashboard  :8501"), tr(lang, "Streamlit, twelve sections", "Streamlit, doce secciones"), color=C["sky"])
    f.node("sm", 670, 460, 270, "Smoke test", "docker compose exec -T dashboard python scripts/smoke_test.py", color=C["green"], tsize=17)
    f.link("init", "vol", None, C["amber"])
    f.link("vol", "api", None, C["violet"], pts=[(580, f.nodes["vol"].bottom), (580, 250), (165, 250), (165, 300)])
    f.link("vol", "as", None, C["violet"], pts=[(580, 250), (485, 250), (485, 300)])
    f.link("vol", "db", None, C["violet"], pts=[(580, 250), (805, 250), (805, 300)])
    f.link("off", "api", None, C["violet"], dashed=True, pts=[(1025, f.nodes["off"].bottom), (1025, 230), (240, 230), (240, 300)])
    f.link("db", "sm", None, C["green"], sides=("b", "t"))
    f.text(30, 500, tr(lang, "Services start only after the init service finishes and report healthy.", "Los servicios arrancan solo cuando el servicio init termina y reportan estar sanos."), 15, C["muted"], 400, "start", wrap=44, line=20)
    return f.render()


def scenario(lang):
    f = Flow(1200, 560, tr(lang, "WiFi Tunja Smart Predictor scenario prediction", "Predicción de escenarios de WiFi Tunja Smart Predictor"))
    cols = [24, 326, 628, 930]
    f.node("a", cols[0], 70, 246, tr(lang, "Inputs", "Entradas"), tr(lang, "synthetic zone, date and time, capacity, optional budget", "zona sintética, fecha y hora, capacidad, presupuesto opcional"), tag="1")
    f.node("b", cols[1], 70, 246, tr(lang, "Scenario builder", "Constructor de escenarios"), "POST /scenario/predict", tag="2")
    f.node("c", cols[2], 70, 246, tr(lang, "Access-point resolver", "Resolvedor de puntos de acceso"), tr(lang, "maps the zone to synthetic access points", "asigna la zona a puntos de acceso sintéticos"), tag="3")
    f.node("d", cols[3], 70, 246, tr(lang, "Historical analogs", "Análogos históricos"), tr(lang, "similar hours from the generated data", "horas similares de los datos generados"), tag="4")
    f.node("e", cols[3], 300, 246, tr(lang, "Features", "Features"), tr(lang, "prediction-time semantics, no leakage", "semántica de tiempo de predicción, sin fuga"), color=C["sky"], tag="5")
    f.node("f", cols[2], 300, 246, tr(lang, "Two models", "Dos modelos"), tr(lang, "classifier for LOW or HIGH, regressor for connections", "clasificador para LOW o HIGH, regresor para conexiones"), color=C["sky"], tag="6")
    f.node("g", cols[1], 300, 246, tr(lang, "Response", "Respuesta"), tr(lang, "class, score, connections estimate and interval", "clase, puntaje, estimación de conexiones e intervalo"), color=C["green"], tag="7")
    f.node("h", cols[0], 300, 246, tr(lang, "Save experiment", "Guardar experimento"), tr(lang, "optional: persisted with provenance and fingerprints", "opcional: se persiste con procedencia y huellas"), color=C["amber"], dashed=True, tag="8")
    for a, b in (("a", "b"), ("b", "c"), ("c", "d")):
        f.link(a, b)
    f.link("d", "e", None, C["sky"])
    for a, b in (("e", "f"), ("f", "g")):
        f.link(a, b, None, C["sky"])
    f.link("g", "h", None, C["amber"], dashed=True)
    f.text(600, 500, tr(lang, "Inputs, history and coordinates are synthetic: results are estimates, not live telemetry.", "Las entradas, el historial y las coordenadas son sintéticos: los resultados son estimaciones, no telemetría en vivo."), 16, C["muted"], 600, "middle")
    return f.render()


ALL = {
    "wifi-leakage": leakage,
    "wifi-models": models,
    "wifi-assistant": assistant,
    "wifi-governance": governance,
    "wifi-official": official,
    "wifi-compose": compose,
    "wifi-scenario": scenario,
}
