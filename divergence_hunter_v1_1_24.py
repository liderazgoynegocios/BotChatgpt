"""
╔══════════════════════════════════════════════════════════════════════════╗
║       DIVERGENCE HUNTER BOT — v1.1.24 (H4 REACTIVATED FOR TURTLE_SOUP)  ║
║       Estrategia: RSI Divergence + S/R + Reversal + Multi-protección   ║
║       Timeframe: H1 | Python + MetaTrader 5 | Exness DEMO/REAL          ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                          ║
║  v1.1.24 — REACTIVAR FILTRO H4 PARA TURTLE_SOUP                         ║
║                                                                          ║
║  EVIDENCIA QUE JUSTIFICA EL CAMBIO:                                      ║
║   Trade        | H4         | ATR   | Resultado     | Score             ║
║   EURUSDm 25/5 | aligned    | 1.041 | +$5.76        | ✅ ganadora       ║
║   UKOILm 25/5  | against    | 1.041 | +$3.48 (BE)   | ⚠️  apenas        ║
║   EURNZDm #1   | against    | 1.034 | −$31.93       | ❌ perdedora      ║
║   EURNZDm #2   | against    | 1.130 | −$30.20       | ❌ perdedora      ║
║                                                                          ║
║  4 trades con TURTLE_SOUP + H4 != aligned → 1 ganadora marginal, 3 mal.║
║  La hipótesis conceptual de v1.1.19 ("TURTLE_SOUP es anti-tendencia,    ║
║  H4 contra es OK") no se sustentó con datos reales.                     ║
║                                                                          ║
║  CAMBIO:                                                                 ║
║  Removido el bypass de TURTLE_SOUP en filtro H4. Ahora TODOS los        ║
║  setups requieren H4 no estar acelerando en contra.                     ║
║                                                                          ║
║  IMPACTO ESPERADO:                                                       ║
║  Menos señales (probablemente -70% de TURTLE_SOUP), pero las que pasen  ║
║  van a tener H4 alineado → mejor probabilidad estadística.              ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.23 — UMBRAL ATR EXPANSION 1.0 → 1.1                               ║
║                                                                          ║
║  DIAGNÓSTICO (martes 26 mayo, 7 horas v1.1.22):                         ║
║  • 3674 setups detectados, 1 sola operación abierta                     ║
║  • EURNZDm SELL cerró -$31.93 (MAE filter 56%)                          ║
║  • Features del trade perdedor:                                          ║
║    - ATR ratio 1.034 (apenas pasó >1.0)                                 ║
║    - H4 against (TURTLE_SOUP exento desde v1.1.19)                      ║
║    - RSI swing 71.6 (sobrecompra)                                       ║
║                                                                          ║
║  PATRÓN ACUMULADO EN JOURNAL (3 trades comparables):                    ║
║   Trade        | H4         | ATR ratio | Resultado                     ║
║   EURUSDm 25/5 | aligned ✅ | 1.041     | +$5.76 ✅                     ║
║   UKOILm 25/5  | against    | 1.041     | +$3.48 (BE)                   ║
║   EURNZDm 26/5 | against    | 1.034     | −$31.93 ❌                    ║
║                                                                          ║
║  FIX: subir el umbral ATR_expansion de 1.0 → 1.1                       ║
║  • EURNZDm habría sido bloqueada (1.034 < 1.1)                          ║
║  • Filtra setups marginales con volatilidad apenas creciente            ║
║  • REAL mode: 1.15 (más conservador)                                    ║
║                                                                          ║
║  PENDIENTE A FUTURO (cuando haya más datos):                            ║
║  • Reactivar filtro H4 para TURTLE_SOUP si patrón se confirma           ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.22 — SMART PROFIT LOCK CON ANÁLISIS DE CONTEXTO                   ║
║                                                                          ║
║  PROBLEMA OBSERVADO:                                                     ║
║  UKOILm peak +$27.96 cerró +$3.48 (5R potencial, capturó 0.06R)         ║
║  GBPCHFm peak +$21.43 cerró +$3.30 (similar)                            ║
║  El dynamic lock dejaba el SL muy bajo y el precio retrocedía sin       ║
║  cerrar a tiempo. Se perdía la mayoría del peak.                        ║
║                                                                          ║
║  NUEVO MECANISMO: cierre al MERCADO por drawdown desde peak.            ║
║  Escalonado según peak alcanzado:                                       ║
║                                                                          ║
║    Peak ≥ 0.3R  → cerrar si baja 40% desde peak                         ║
║    Peak ≥ 0.5R  → cerrar si baja 30% desde peak                         ║
║    Peak ≥ 1.0R  → cerrar si baja 25%                                    ║
║    Peak ≥ 2.0R  → cerrar si baja 20%                                    ║
║    Peak ≥ 3.0R  → cerrar si baja 15%                                    ║
║                                                                          ║
║  CON ANÁLISIS DE CONTEXTO (antes de cerrar):                            ║
║  Score 0-4 sobre últimas 5 velas M1:                                    ║
║    +1 si última vela M1 cerró a favor del trade                         ║
║    +1 si volumen creciente últimas 3 M1                                 ║
║    +1 si precio < 15% lejos del peak                                    ║
║    +1 si EMA5 M5 pendiente a favor                                      ║
║                                                                          ║
║  Si score ≥ 3 → gracia 5 min (el mercado puede volver a subir)         ║
║  Si score < 3 → cerrar inmediatamente al precio actual                  ║
║  Drawdown ≥ 45% → cerrar SIEMPRE (sin importar contexto)               ║
║                                                                          ║
║  APLICADO A UKOILm DE HOY:                                              ║
║  Peak $27.96 → baja a $19.32 (31% drawdown) → score ~2 → cierre        ║
║  Resultado estimado: +$19 en vez de +$3.48 (mejora 5.5x)               ║
║                                                                          ║
║  COEXISTE CON dynamic lock:                                              ║
║  - Dynamic lock: ajusta SL en el broker (red de seguridad)              ║
║  - Smart lock: cierre activo al mercado cuando se detecta retroceso     ║
║                                                                          ║
║  Nuevos logs:                                                            ║
║  🎯 SMART LOCK drawdown X% peak Y.YR ctx:S/4                            ║
║  🎯 SMART LOCK drawdown X% pero contexto favorable — gracia 5 min       ║
║  🎯 SMART LOCK SEVERO drawdown ≥45% — cierre forzado                    ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  FIXES INCLUIDOS EN v1.1.22 (sin nueva versión):                        ║
║                                                                          ║
║  Bug peak_r en trade_journal:                                            ║
║  _position_max_favorable YA guarda R-multiples, no USD. Se eliminó la   ║
║  división extra por risk_usd_intended. Ahora peak_r refleja el peak     ║
║  real del trade (UKOILm 0.49R en vez de 0.01).                          ║
║                                                                          ║
║  Bug close_reason poco informativo:                                      ║
║  Se agregó dict _close_reasons que cada mecanismo de cierre/SL move     ║
║  actualiza con motivo explícito ("MAE filter 52%", "smart_lock_close",  ║
║  "Time Stop 1h", etc). Al cerrar la posición, _record_close prioriza    ║
║  el motivo explícito sobre la inferencia heurística.                    ║
║                                                                          ║
║  Esto permite análisis correcto del journal a posteriori.               ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.21 — TP DINÁMICO POR ATR + COOLDOWN POR SESIÓN                    ║
║                                                                          ║
║  CAMBIO 1: TP dinámico (capturar explosiones)                           ║
║  ─────────────────────────────────────────                              ║
║  • ATR ratio ≥ 1.3 → TP a 4R  (mercado expandiéndose fuerte)            ║
║  • ATR ratio ≥ 1.0 → TP a 3R  (default actual)                          ║
║  • ATR ratio < 1.0 → TP a 2R  (chop, salir antes)                       ║
║                                                                          ║
║  Justificación: las "explosiones" tipo DE30m +$60 ocurren cuando el     ║
║  mercado tiene momentum. En ese contexto, TP fijo a 3R nos hace dejar   ║
║  ganancias en la mesa. En chop, esperar 3R suele terminar en BE o MAE.  ║
║                                                                          ║
║  Nuevo log: 🎚️ [PAR] TP dinámico: 4.0R — ATR ratio 1.42 ≥1.3            ║
║                                                                          ║
║  CAMBIO 2: Cooldown anti-cluster por sesión                             ║
║  ──────────────────────────────────────────                             ║
║  Hora UTC      | Cooldown                                                ║
║  13-17         | 5 min   (overlap London/NY — máxima actividad)         ║
║  8-13          | 8 min   (London open)                                  ║
║  17-21         | 10 min  (NY sola)                                      ║
║  0-7           | 15 min  (Asia, incl. apertura JPY lunes)               ║
║  21-24, 7-8    | 20 min  (zonas quiet)                                  ║
║                                                                          ║
║  Justificación: en overlap LON/NY hay más señales válidas simultáneas.  ║
║  Cooldown de 10 min era demasiado para esa ventana, demasiado poco      ║
║  para Asia tarde donde el ruido es mayor.                               ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.20 — A/B TESTING DEL FILTRO H4 PARA TURTLE_SOUP                   ║
║                                                                          ║
║  CONTEXTO:                                                               ║
║  v1.1.18 introdujo filtro H4 estricto (bloqueaba TURTLE_SOUP cuando     ║
║  H4 aceleraba en contra). En 9 horas → 1327 TURTLE_SOUP bloqueadas,    ║
║  0 trades abiertos. v1.1.19 eximió TURTLE_SOUP del H4 para destrabar.   ║
║                                                                          ║
║  DUDA REAL: ¿el filtro H4 sobre TURTLE_SOUP es bueno o malo?            ║
║  Conceptualmente: TURTLE_SOUP es anti-tendencia, H4 alcista + slope+    ║
║    es exactamente el contexto válido del setup → eximir tiene sentido.  ║
║  Datos disponibles: 0 trades con filtro activo, no podemos saber.      ║
║                                                                          ║
║  SOLUCIÓN: A/B logging — no doble bot.                                  ║
║  Lógica de v1.1.19 (TURTLE_SOUP exento) sigue activa.                   ║
║  PERO: cuando una TURTLE_SOUP pasaría exenta y H4 SÍ habría bloqueado,  ║
║  el journal lo registra con campo h4_would_block=1.                     ║
║                                                                          ║
║  ANÁLISIS POSTERIOR:                                                     ║
║  Después de 20-30 trades, filtrar el CSV:                               ║
║    - trades con h4_would_block=1 → ¿cómo performan?                     ║
║    - trades con h4_would_block=0 → baseline                             ║
║  Si los h4_would_block=1 son sistemáticamente peores → reactivar filtro.║
║  Si son iguales o mejores → confirmar exención (v1.1.19 correcto).      ║
║                                                                          ║
║  Nuevo log: 🧪 [...] TURTLE_SOUP exento (A/B logging)                   ║
║  Nuevo campo CSV: h4_would_block (0/1)                                  ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.19 — TURTLE_SOUP EXENTO DEL FILTRO H4                             ║
║                                                                          ║
║  DIAGNÓSTICO (lunes 25 mayo, 9 horas v1.1.18):                          ║
║  • 2675 setups detectados, 2675 rechazados (100%)                       ║
║  • 1327 rechazos por H4 (50%) → TODOS eran TURTLE_SOUP                  ║
║  • 0 trades abiertos en 9 horas                                         ║
║                                                                          ║
║  CAUSA RAÍZ:                                                             ║
║  TURTLE_SOUP es un setup de FALSO BREAKOUT anti-tendencia. Un           ║
║  SELL TURTLE_SOUP ocurre PORQUE el H4 es alcista y el precio rompe      ║
║  al alza para luego revertir. Filtrar por H4 alcista + slope>0          ║
║  bloqueaba exactamente el contexto que define el setup.                 ║
║                                                                          ║
║  FIX:                                                                    ║
║  • TURTLE_SOUP: exento del filtro H4 (igual que está exento del         ║
║    filtro de "vela de reversión" — por la misma razón)                  ║
║  • DIVERGENCE + EXHAUSTION: filtro H4 se mantiene intacto              ║
║                                                                          ║
║  Tabla filtros por setup (completa):                                    ║
║  ┌────────────────┬──────────┬──────────┬──────────┐                    ║
║  │ Filtro         │ DIV      │ EXHAUST  │ TURTLE   │                    ║
║  ├────────────────┼──────────┼──────────┼──────────┤                    ║
║  │ Vela reversión │ ✅       │ ✅       │ ❌ exento │                    ║
║  │ Cerca S/R      │ ✅       │ ✅       │ ❌ exento │                    ║
║  │ Vela confirm.  │ estricta │ estricta │ laxa     │                    ║
║  │ H4 context     │ ✅       │ ✅       │ ❌ exento │ v1.1.19           ║
║  │ ATR expansion  │ ✅       │ ✅       │ ✅       │                    ║
║  └────────────────┴──────────┴──────────┴──────────┘                    ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.18 — FILTROS DE CONTEXTO BASADOS EN TRADE JOURNAL REAL            ║
║                                                                          ║
║  EVIDENCIA (6 trades del journal, 22 mayo):                             ║
║  • H4 = neutral en 6/6 trades (100%) — WR 17%, P&L −$57.95             ║
║  • ATR contrayendo (ratio ≤ 1.0) en 6/6 trades                         ║
║                                                                          ║
║  FIX 1: BUG _check_h4_alignment (crítico)                               ║
║  La función v1.1.2-v1.1.17 devolvía SIEMPRE None para reversals         ║
║  (TURTLE_SOUP + DIVERGENCE), haciendo que el filtro H4 nunca actuara.   ║
║  Nueva lógica: bloquear si H4 está acelerando en contra (EMA10 slope):  ║
║  • BUY: bloquear si H4 bear Y slope EMA10 < 0 (bajando más)            ║
║  • SELL: bloquear si H4 bull Y slope EMA10 > 0 (subiendo más)          ║
║  • Dejar pasar si H4 neutral o empieza a girar (favorable para reversal)║
║                                                                          ║
║  FIX 2: ATR Expansion filter (nuevo Filtro 5)                           ║
║  Solo entrar cuando ATR actual ≥ ATR promedio de las 50 velas pasadas.  ║
║  En chop/lateral, el ATR contrae → señales de reversal tienen poco      ║
║  recorrido → operaciones mueren en BE o MAE pequeño.                    ║
║  require_atr_expansion = True, atr_expansion_min_ratio = 1.0           ║
║                                                                          ║
║  Nuevos logs de rechazo:                                                 ║
║  📋 RECHAZO [...] H4 acelerando en contra                               ║
║  📋 RECHAZO [...] ATR contrayendo (ratio=X.XXX < 1.0)                   ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.17 — FIX DeprecationWarning de datetime.utcnow()                  ║
║                                                                          ║
║  Sin cambios de comportamiento. Solo limpieza de warning.               ║
║                                                                          ║
║  Reemplazos:                                                             ║
║  • datetime.utcnow() → datetime.now(timezone.utc).replace(tzinfo=None)  ║
║  • 2 ocurrencias arregladas en _capture_open_metadata y _record_close   ║
║                                                                          ║
║  El comportamiento de timestamp() y operaciones aritméticas con datetime║
║  se mantiene idéntico — el .replace(tzinfo=None) preserva el valor      ║
║  numérico exacto que utcnow() devolvía.                                 ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.16 — FIX CRÍTICO: cálculo de lote en símbolos con currency_profit ║
║            diferente a la moneda de la cuenta                            ║
║                                                                          ║
║  BUG DETECTADO en v1.1.15:                                               ║
║  JP225m con risk_intended $47 abrió 19 lotes. SL real estimado: $24.    ║
║  El bot abrió ~2× los lotes que debería para el riesgo configurado.     ║
║  Caso real: P&L al MAE 52% del SL = -$12.40 (cuando deberían haber sido ║
║  -$24.50 si el sizing fuera correcto).                                  ║
║                                                                          ║
║  CAUSA RAÍZ:                                                             ║
║  El bot usaba sym.trade_tick_value, que en MT5 es ALIAS de              ║
║  trade_tick_value_profit. Para contratos con currency_profit ≠ moneda   ║
║  de la cuenta (ej: JP225m cotizado en JPY sobre cuenta USD),            ║
║  trade_tick_value_loss puede diferir y es el que importa para sizing    ║
║  conservador.                                                            ║
║                                                                          ║
║  FIX (3 partes):                                                         ║
║  1. Usar trade_tick_value_loss prioritariamente (más conservador)       ║
║     Fallback a _profit y luego al default.                              ║
║  2. Logging DEBUG completo del cálculo (auditoría).                     ║
║  3. Validación de sanidad: si el riesgo estimado supera 2× el target    ║
║     intentado, ABORTAR la orden (proteger de bugs futuros similares).   ║
║     Warning si supera 1.5×.                                              ║
║                                                                          ║
║  IMPACTO:                                                                ║
║  • Lotes correctos en JP225m y otros índices/símbolos con cross-currency║
║  • Riesgo efectivo = riesgo intentado (no la mitad ni el doble)         ║
║  • Telemetría: si vuelve a haber discrepancia, queda registrada         ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.15 — INSTRUMENTACIÓN PARA SCORING DINÁMICO                        ║
║                                                                          ║
║  Sin cambios de comportamiento. Únicamente AGREGA información.          ║
║                                                                          ║
║  NUEVO: Trade Journal CSV (logs/trade_journal.csv)                      ║
║  Por cada trade captura el snapshot del contexto al abrir + resultado:  ║
║                                                                          ║
║  Campos guardados:                                                       ║
║  • Identificación: ticket, símbolo, dirección, setup                    ║
║  • Tiempos: open_time, close_time, duración                             ║
║  • Precios: entry, sl_initial, tp, close_price, volumen, riesgo, P&L    ║
║  • Contexto al ABRIR (features para scoring):                           ║
║    - RSI swing (calidad técnica de la divergencia)                      ║
║    - RSI actual (si la señal es fresca o stale)                         ║
║    - ATR al abrir                                                       ║
║    - ATR ratio vs últimas 50 velas (volatilidad expandiéndose o no)    ║
║    - H4 trend / aligned                                                  ║
║    - Distancia al S/R en ATR                                            ║
║    - Hora UTC + sesión (asian/london/overlap/ny/quiet)                  ║
║    - Spread al abrir                                                    ║
║    - Global direction % (placeholder, requiere implementación)          ║
║  • Trayectoria: peak_r, max_adverse_r                                   ║
║  • Resultado: close_reason, win (1/0)                                   ║
║                                                                          ║
║  USO PARA ANÁLISIS POSTERIOR:                                            ║
║  Cuando lleguemos a 50+ trades cerrados, importar el CSV en pandas y    ║
║  buscar correlaciones features → win/peak_r. Eso nos dirá qué           ║
║  combinaciones generan los TP_HIT vs cuáles se mueren en BE.            ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.14 — CERRAR EL AGUJERO BE → DYNAMIC LOCK                          ║
║                                                                          ║
║  DIAGNÓSTICO MIÉRCOLES 20/05 (v1.1.13):                                 ║
║  • 5 trades cerrados, 4 ganadoras cerraron en BE (+$0.05/$0.88/$1.00/   ║
║    $1.38), 1 perdedora −$10.27 → Total −$6.96                            ║
║  • Backtest predijo +$24 promedio en SL_HIT. Realidad: +$0.83.          ║
║  • Causa identificada: AGUJERO entre 0.5R (BE) y 1.0R (dynamic lock).    ║
║    Operaciones que alcanzaban 0.7-0.9R quedaban con SL en BE y           ║
║    cerraban en ~$0. NO se beneficiaban del dynamic lock porque el        ║
║    umbral mínimo era 1.0R.                                               ║
║                                                                          ║
║  FIX:                                                                    ║
║  • dynamic_lock_min_r: 1.0 → 0.5                                        ║
║  • Nuevos escalones agregados a la tabla:                               ║
║    - peak ≥0.5R → asegura 20% del peak (~+0.10R)                        ║
║    - peak ≥0.7R → asegura 25% (~+0.175R)                                 ║
║    - peak ≥1.0R → asegura 30% (sin cambio)                              ║
║    - resto igual                                                         ║
║                                                                          ║
║  EFECTO ESPERADO sobre las 4 ganadoras chicas del miércoles:            ║
║  • Si peak fue ~0.7R, ahora habrían cerrado con +0.175R (~+$3.50)       ║
║    en vez de en BE (~$0)                                                ║
║  • Cambio acumulado: ~+$14 sobre 4 trades                               ║
║                                                                          ║
║  RIESGO:                                                                 ║
║  • Una operación que alcance 0.5R y vuelva a caer ahora ya queda        ║
║    protegida, pero si después se recupera fuerte, el SL apretado puede  ║
║    sacarla antes de tiempo.                                              ║
║  • Mitigado: la fracción es modesta (20%) y solo asegura cuando el peak ║
║    ya llegó. No corta operaciones que aún están subiendo.                ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.13 — ANTI-CLUSTER 20 → 10 MIN                                     ║
║                                                                          ║
║  DATO DEL MARTES (v1.1.12 corriendo):                                   ║
║  • 443 señales válidas detectadas                                       ║
║  • Solo 5 operaciones abiertas                                          ║
║  • ~180 señales bloqueadas por anti-clustering                          ║
║  • Total bloqueos por Anti-clustering "X min < 20min": predominante     ║
║                                                                          ║
║  HIPÓTESIS:                                                              ║
║  Anti-cluster 20 min era muy restrictivo en sesiones de alta actividad. ║
║  Las señales válidas vienen en clusters cuando el mercado se mueve.     ║
║  Bajar a 10 min permite tomar la 2da y 3era señal del cluster.          ║
║                                                                          ║
║  COMPROMISO:                                                             ║
║  Único cambio, fácilmente reversible. Anti-cluster por símbolo          ║
║  (min_minutes_same_symbol=240) sigue protegiendo apilamiento del        ║
║  mismo par.                                                              ║
║                                                                          ║
║  PARÁMETROS:                                                             ║
║  • min_minutes_between_trades: 20 → 10                                  ║
║  • Todo lo demás intacto vs v1.1.12                                     ║
║                                                                          ║
║  TEST:                                                                   ║
║  Si los próximos 20-30 trades dan métricas cercanas al backtest         ║
║  (WR ≥ 50%, PF ≥ 2, expectancy ≥ $5/trade) → el cambio era correcto.    ║
║  Si los resultados son peores → revertir a 20.                           ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.12 — FILTRO LAXO DE MOMENTUM PARA TURTLE_SOUP                     ║
║                                                                          ║
║  RESULTADO v1.1.11 (4 trades cerradas, 1 abierta al cierre):            ║
║  • EURGBPm  −$3.43  (MAE filter)                                        ║
║  • EURJPYm  −$10.59 (MAE filter — el más doloroso)                      ║
║  • EURCADm  −flotante (sin cierre en log al momento)                    ║
║  • CHFJPYm  −$0.14  (MAE filter)                                        ║
║  4/4 perdedoras → TURTLE_SOUP sin filtro de confirmación abre contra    ║
║  el flujo inmediato del mercado.                                        ║
║                                                                          ║
║  SOLUCIÓN INTERMEDIA:                                                    ║
║  Nueva función _check_confirmation_candle_lax() para TURTLE_SOUP.       ║
║                                                                          ║
║  Filtro LAXO acepta:                                                    ║
║  • Vela actual en la dirección del trade (cualquier tamaño)             ║
║  • Doji (cuerpo < 60% del rango)                                        ║
║  • Vela actual en contra pero indecisa                                  ║
║                                                                          ║
║  Filtro LAXO rechaza SOLO si:                                            ║
║  • La vela actual Y la anterior son fuerte contrarias                   ║
║    (ambas con cuerpo > 60% del rango, ambas en contra)                  ║
║  • Es decir: hay momentum claro y reciente en contra de la entrada      ║
║                                                                          ║
║  Tabla resultante de filtros por setup:                                 ║
║  ┌──────────────┬─────────────────┬──────────────────────┐              ║
║  │ Setup        │ Vela reversión  │ Vela confirmación    │              ║
║  ├──────────────┼─────────────────┼──────────────────────┤              ║
║  │ DIVERGENCE   │ Obligatoria     │ Estricta             │              ║
║  │ EXHAUSTION   │ Obligatoria     │ Estricta             │              ║
║  │ TURTLE_SOUP  │ N/A (ya lo es)  │ LAXA (nuevo v1.1.12) │              ║
║  └──────────────┴─────────────────┴──────────────────────┘              ║
║                                                                          ║
║  Resultado esperado: menos señales que v1.1.11 (las que tenían          ║
║  momentum claro en contra se filtran), pero más que v1.1.10             ║
║  (las dojis e indecisas pasan). Mejor calidad de entrada.               ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.11 — DESBLOQUEAR TURTLE_SOUP                                      ║
║                                                                          ║
║  DIAGNÓSTICO v1.1.10 (3h23m de datos reales):                           ║
║  • 283 setups detectados, 100% TURTLE_SOUP                              ║
║  • 283 rechazos (100%), TODOS por "sin vela de confirmación"            ║
║  • 0 operaciones abiertas                                               ║
║  • DIVERGENCE y EXHAUSTION no aparecieron en ese período                ║
║                                                                          ║
║  CAUSA RAÍZ:                                                             ║
║  TURTLE_SOUP es por definición una vela de reversión (falso breakout    ║
║  que reentra al rango). El filtro "vela de reversión" del Filtro 1      ║
║  YA lo exime correctamente. Pero el filtro "vela de confirmación"       ║
║  (Filtro 3, v1.1.3) le pedía OTRA vela alcista/bajista al cierre H1.    ║
║  En mercado lateral, ese filtro bloqueaba 100% de las TURTLE_SOUP.      ║
║                                                                          ║
║  FIX:                                                                    ║
║  • Vela de confirmación: opcional para TURTLE_SOUP, obligatoria         ║
║    para DIVERGENCE y EXHAUSTION.                                        ║
║                                                                          ║
║  Tabla resultante de filtros por setup:                                 ║
║  ┌──────────────┬─────────────────┬──────────────────────┐              ║
║  │ Setup        │ Vela reversión  │ Vela confirmación    │              ║
║  ├──────────────┼─────────────────┼──────────────────────┤              ║
║  │ DIVERGENCE   │ Obligatoria     │ Obligatoria          │              ║
║  │ EXHAUSTION   │ Obligatoria     │ Obligatoria          │              ║
║  │ TURTLE_SOUP  │ N/A (ya lo es)  │ N/A (ya lo es) NEW   │              ║
║  └──────────────┴─────────────────┴──────────────────────┘              ║
║                                                                          ║
║  Sigue intacto el filtro de tope ATR (v1.1.8/9) y el resto.             ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.10 — DIAGNÓSTICO DEL FUNNEL DE SEÑALES                            ║
║                                                                          ║
║  PROBLEMA: pocas señales abriendo, sin visibilidad de qué filtros       ║
║  están descartando cuáles oportunidades.                                ║
║                                                                          ║
║  CAMBIO: Los rechazos por filtros pasan de log.debug a log.info.        ║
║                                                                          ║
║  Logs nuevos visibles en cada ciclo:                                    ║
║  • 🔍 SETUP detectado: <tipo> <dirección> — aplicando filtros…          ║
║  • 📋 RECHAZO [<par>] <tipo> <dir>: sin vela de reversión               ║
║  • 📋 RECHAZO [<par>] <tipo> <dir>: lejos de S/R                        ║
║  • 📋 RECHAZO [<par>] <tipo> <dir>: sin vela de confirmación            ║
║  • 📋 RECHAZO [<par>] <tipo> <dir>: precio fuera de zona o stale        ║
║  • 📋 RECHAZO [<par>] <tipo> <dir>: contra tendencia H4                 ║
║                                                                          ║
║  Comandos útiles para analizar el log:                                  ║
║  grep "🔍 SETUP" log     → cuántos setups se detectan                   ║
║  grep "📋 RECHAZO" log   → cuántos y por qué se rechazan                ║
║  grep "✅ ABIERTA" log   → cuántos sobreviven hasta abrir                ║
║                                                                          ║
║  Sin cambios de comportamiento — sólo más visibilidad.                  ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.9 — AFLOJAR EL TOPE DE ENTRADA (era demasiado estricto)           ║
║                                                                          ║
║  PROBLEMA v1.1.8:                                                        ║
║  19 horas corriendo (lun 11:46 UTC → mar 06:36 UTC), 1 sola señal       ║
║  (bloqueada por spread). max_entry_distance_atr = 1.5 era tan estricto  ║
║  que filtraba TODAS las señales en 39 instrumentos.                     ║
║                                                                          ║
║  FIX:                                                                    ║
║  • max_entry_distance_atr: 1.5 → 2.5                                    ║
║  • Sigue evitando el caso bug NZDUSDm (probablemente 4+ ATR del swing)  ║
║  • Permite entradas con rebote moderado (típico de divergencias reales) ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.8 — NO ENTRAR EN LA CIMA DEL REBOTE                               ║
║                                                                          ║
║  BUG DETECTADO en v1.1.7:                                                ║
║  Caso real NZDUSDm (lunes 10:27 UTC, P&L -$5.10):                       ║
║  - Divergencia BUY detectada en swing low con RSI <32 (válida)          ║
║  - PERO el precio ya había rebotado mucho (RSI actual 65.3)             ║
║  - Filtro _check_price_position solo verificaba que el precio NO        ║
║    estuviera bajo el swing low. No tenía tope superior.                 ║
║  - Resultado: entramos en la cima del rebote → caída inmediata          ║
║                                                                          ║
║  FIX:                                                                    ║
║  • _check_price_position: agregar tope MÁX de distancia al swing         ║
║    BUY: precio no más de 1.5×ATR por ENCIMA del swing low                ║
║    SELL: precio no más de 1.5×ATR por DEBAJO del swing high              ║
║  • Aplica también a EXHAUSTION (mismo tipo de filtro)                    ║
║                                                                          ║
║  MEJORA DE LOGGING:                                                      ║
║  • Antes: "SEÑAL BUY | RSI: 65.3"  ← engañoso (era el RSI actual)        ║
║  • Ahora: "SEÑAL BUY | RSI swing: 28.4 | RSI now: 65.3"                  ║
║    → vas a ver de un vistazo si la divergencia es fresca o ya rebotó    ║
║                                                                          ║
║  Resultado esperado: menos señales, pero las que pasen serán            ║
║  entradas frescas (precio cerca del extremo), no rebotes ya consumados. ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.7 — TRAILING DINÁMICO BASADO EN PEAK FLOTANTE                     ║
║                                                                          ║
║  PROBLEMA v1.1.6:                                                        ║
║  Locks fijos hasta 3R. Si una operación llega a +7R (ej: XAGUSDm +$30)  ║
║  y retrocede, solo queda asegurado +2R (+$8). Se devuelven $22.         ║
║                                                                          ║
║  SOLUCIÓN: Lock dinámico % del pico alcanzado.                          ║
║  El bot trackea el R máximo flotante por ticket. A medida que sube,     ║
║  asegura un % progresivamente mayor del pico.                           ║
║                                                                          ║
║  Tabla de locks dinámicos:                                              ║
║  • Pico ≥1.0R → asegura 30% del pico                                    ║
║  • Pico ≥1.5R → asegura 50%                                             ║
║  • Pico ≥2.0R → asegura 60%                                             ║
║  • Pico ≥3.0R → asegura 65%                                             ║
║  • Pico ≥4.0R → asegura 70%                                             ║
║  • Pico ≥5.0R → asegura 75%                                             ║
║  • Pico ≥6.0R → asegura 80%                                             ║
║  • Pico ≥8.0R → asegura 85%                                             ║
║                                                                          ║
║  Ejemplo XAGUSDm pico +7R ($28):                                        ║
║  • v1.1.6: protegía +2R ($8) — devolvía $20 si retrocedía              ║
║  • v1.1.7: protege ~80% = +5.6R ($22) — devuelve solo $6                ║
║                                                                          ║
║  Convive con locks fijos (se usa el SL más favorable).                  ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.6 — DIVERGENCIA FRESCA Y DIRECCIONAL                              ║
║                                                                          ║
║  PROBLEMA v1.1.5: las operaciones quedaban flotando sin "explotar".     ║
║                                                                          ║
║  CAUSA RAÍZ: la detección de divergencia usaba min(rsi1,rsi2) <= 35.    ║
║  Bastaba con que el PRIMER swing (viejo) estuviera en sobreventa.       ║
║  El segundo swing (donde entramos) podía estar en RSI 45 = neutro.      ║
║  → Entrábamos cuando el rebote YA había empezado, sin impulso fresco.   ║
║                                                                          ║
║  FIX:                                                                    ║
║  • BUY: el SEGUNDO swing low (el reciente) debe estar en RSI ≤ 32       ║
║  • SELL: el SEGUNDO swing high (el reciente) debe estar en RSI ≥ 68     ║
║  • Zonas más estrictas: 35→32 / 65→68                                   ║
║                                                                          ║
║  Resultado esperado:                                                    ║
║  • Menos señales, pero todas en extremos reales                         ║
║  • Operaciones que se mueven a favor desde la entrada                   ║
║  • Menos trades "tibios" que quedan flotando                            ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.5 — DESBLOQUEAR DIVERSIFICACIÓN                                   ║
║                                                                          ║
║  Problema v1.1.4: anti-clustering 60min bloqueaba pares DIFERENTES.     ║
║  En 2hs solo abrió 1 trade (otras señales válidas bloqueadas).          ║
║                                                                          ║
║  • min_minutes_between_trades 60 → 20 (entre pares distintos)           ║
║  • min_minutes_same_symbol 240 → 240 (mantenido: anti-apilamiento)      ║
║                                                                          ║
║  Lógica: cooldown CORTO entre pares distintos (diversificación),        ║
║          cooldown LARGO en el mismo par (evitar apilar pérdidas).       ║
║                                                                          ║
║  Resto de loss containment de v1.1.4 mantenido intacto.                 ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.4 — CORTAR PÉRDIDAS ANTES DE QUE CREZCAN                          ║
║                                                                          ║
║  🔻 RIESGO POR TRADE:                                                    ║
║  • risk_pct_base 5.0% → 2.0% (pérdida típica: $50 → $20)                ║
║  • max_trades 10 → 5 (menos exposición simultánea)                      ║
║  • min_minutes_between_trades 30 → 60 (evita apilar pérdidas)           ║
║                                                                          ║
║  ⚡ CIERRE TEMPRANO DE PERDEDORAS:                                        ║
║  • mae_threshold_pct 70% → 50% (cierra a mitad del SL recorrido)        ║
║  • grace_period_minutes 30 → 15 (empieza a proteger antes)              ║
║  • time_stop_1h_sl_pct 70% → 50% (SL agresivo a la 1h sin avance)       ║
║                                                                          ║
║  Resultado esperado:                                                    ║
║  • Pérdida máxima por trade: ~$10-$15 (en vez de ~$35-$50)              ║
║  • Pérdidas crecientes cortadas más rápido                              ║
║  • Menos trades simultáneos = menos correlación destructiva             ║
║                                                                          ║
║  ────────────────────────────────────────────────────────────────       ║
║  v1.1.3 — SOLO CAMBIOS DE CALIDAD DE ENTRADA                            ║
║                                                                          ║
║  📥 NUEVOS FILTROS PRE-ENTRY:                                            ║
║  1. Vela de confirmación obligatoria                                    ║
║     - BUY: última vela debe ser alcista (close > open)                  ║
║     - SELL: última vela debe ser bajista (close < open)                 ║
║     - Vela anterior contra-trend fuerte (>1.5x) bloquea                 ║
║                                                                          ║
║  2. Precio actual en zona favorable                                     ║
║     - TURTLE_SOUP: precio no debe estar fuera del extremo               ║
║     - DIVERGENCE: precio cerca del swing point del setup                ║
║     - EXHAUSTION: precio no debe haber roto el pin extreme              ║
║                                                                          ║
║  3. Spread + buffer no consume SL                                       ║
║     - Spread/SL ratio: 30% → 20%                                        ║
║     - +5pts buffer en el cálculo (cubre slippage)                       ║
║     - Entrada cerca del SL (>25% camino) → SKIP                         ║
║                                                                          ║
║  MANTIENE TODO LO DEMÁS de v1.1.2:                                       ║
║  • Risk 5%, max trades 10, daily 5%, weekly 12%                         ║
║  • Smart Exit (gracia 30min, T+1h SL 70%, T+2h cierre)                  ║
║  • MAE filter 70%, Risk adaptativo                                       ║
║  • Profit Locker (BE 0.5R, TP1 1R, locks progresivos)                   ║
║  • Cooldown símbolo 4hs, correlación USD max 2                          ║
║                                                                          ║
║  Resultado esperado: menos operaciones, mejor timing,                   ║
║  menos pérdidas que arrancan ya perdiendo                               ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
"""

import MetaTrader5 as mt5
import pandas as pd
import numpy as np
import time
import json
import logging
import os
from datetime import datetime, time as dt_time, timezone
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Tuple

# ═══════════════════════════════════════════════════════════════════════════
#  CONFIGURACIÓN
# ═══════════════════════════════════════════════════════════════════════════

# Credenciales (reemplazar con las tuyas)
_login    = 198259365
_password = "TU_PASSWORD"
_server   = "Exness-MT5Trial9"


@dataclass
class Config:
    # ── MT5 ──────────────────────────────────────────
    login    = _login
    password = _password
    server   = _server
    mt5_path = r"C:\Program Files\MetaTrader 5 EXNESS\terminal64.exe"
    magic    = 2026051301  # ID único del bot

    # ══════════════════════════════════════════════════════════════
    # MODO DE OPERACIÓN — CRÍTICO ANTES DE PASAR A REAL
    # ══════════════════════════════════════════════════════════════
    # "DEMO"  → Configuración agresiva para testing
    # "REAL"  → Configuración conservadora para dinero real
    # ══════════════════════════════════════════════════════════════
    MODE = "DEMO"   # ⚠️  CAMBIAR A "REAL" SOLO DESPUÉS DE VALIDACIÓN
    
    # Timeframe
    timeframe = mt5.TIMEFRAME_H1  # H1 - sweet spot institucional
    
    # ──────────────────────────────────────────────────────────────
    # CONFIGURACIÓN AUTOMÁTICA SEGÚN MODO
    # ──────────────────────────────────────────────────────────────
    
    if MODE == "DEMO":
        # ── Riesgo BASE (v1.1.4 — Loss Containment) ──
        risk_pct_base      = 5.0    # v1.1.18 demo lab: 5% para stress testing
        risk_pct           = 5.0    # v1.1.18 demo lab: 5%
        max_trades         = 5      # v1.1.4: 10→5 (menos exposición simultánea)
        max_per_direction  = 2
        max_per_symbol     = 1
        daily_loss_limit   = 5.0    # v1.1.2: 15→5%
        weekly_loss_limit  = 12.0   # v1.1.2: 25→12%
        min_minutes_between_trades = 10   # v1.1.13: 20→10 (capturar más en sesiones activas)
        min_minutes_same_symbol    = 240  # 4hs (mantenido: anti-apilamiento)
        max_usd_correlated         = 2    # v1.1.2: 3→2
        intraday_dd_pause_pct      = 3.0  # v1.1.2: 5→3%
        intraday_dd_pause_minutes  = 60
        
        # === RISK ADAPTATIVO (v1.1.2) ===
        adaptive_risk_enabled      = True
        losses_for_risk_reduction  = 2     # 2 pérdidas seguidas → risk/2
        wins_for_risk_restore      = 3     # 3 wins → vuelve a base
        risk_reduction_factor      = 0.5   # baja a 50%
        
        # === PRE-ENTRY FILTERS (v1.1.2) ===
        require_momentum_confirm   = True  # 3 velas en dirección
        momentum_bars_required     = 2     # min 2 de 3
        max_spread_to_sl_pct       = 0.20  # v1.1.3: 30→20% (más estricto, no entrar perdiendo)
        require_h4_confirmation    = True  # H4 debe tener tendencia clara (no neutral)
        # v1.1.18: ATR expansion filter
        require_atr_expansion      = True   # ATR actual debe superar el promedio histórico
        atr_expansion_min_ratio    = 1.1    # v1.1.23: 1.0→1.1 (filtrar setups marginales)
        
        # === SMART EXIT (v1.1.4 — más agresivo cortando perdedoras) ===
        time_stop_enabled          = True
        grace_period_minutes       = 15    # v1.1.4: 30→15 (proteger antes)
        time_stop_1h_sl_pct        = 0.50  # v1.1.4: 0.70→0.50 (SL más cerca a la 1h)
        time_stop_2h_force_close   = True  # T+2h sin +0.5R → cierre
        mae_threshold_pct          = 0.50  # v1.1.4: 0.70→0.50 (cortar a mitad del SL)
        
        # SL/TP
        sl_atr_mult        = 1.2
        tp1_r_multiple     = 1.0
        tp2_r_multiple     = 3.0
        max_slippage_pts   = 20
        operate_start_hour = 0
        operate_end_hour   = 23
        
    elif MODE == "REAL":
        # ── REAL (Hougaard standard + máxima protección) ──
        risk_pct_base      = 1.0
        risk_pct           = 1.0
        max_trades         = 2
        max_per_direction  = 1
        max_per_symbol     = 1
        daily_loss_limit   = 3.0
        weekly_loss_limit  = 7.0
        min_minutes_between_trades = 60
        min_minutes_same_symbol    = 360  # 6hs
        max_usd_correlated         = 1
        intraday_dd_pause_pct      = 2.0
        intraday_dd_pause_minutes  = 120
        
        # Risk adaptativo MÁS estricto
        adaptive_risk_enabled      = True
        losses_for_risk_reduction  = 1     # 1 pérdida → reduce
        wins_for_risk_restore      = 5     # 5 wins → restore (más exigente)
        risk_reduction_factor      = 0.5
        
        # Pre-entry filters (TODOS activos)
        require_momentum_confirm   = True
        momentum_bars_required     = 3     # exigente: 3 de 3
        max_spread_to_sl_pct       = 0.20  # 20% más estricto
        require_h4_confirmation    = True
        require_atr_expansion      = True
        atr_expansion_min_ratio    = 1.15   # v1.1.23 REAL: más estricto que demo
        
        # Smart exit más estricto
        time_stop_enabled          = True
        grace_period_minutes       = 45
        time_stop_1h_sl_pct        = 0.60  # más agresivo
        time_stop_2h_force_close   = True
        mae_threshold_pct          = 0.65  # más agresivo
        
        sl_atr_mult        = 1.5
        tp1_r_multiple     = 1.5
        tp2_r_multiple     = 2.5
        max_slippage_pts   = 10
        operate_start_hour = 8
        operate_end_hour   = 17
    
    else:
        raise ValueError(f"MODE debe ser 'DEMO' o 'REAL', no '{MODE}'")
    
    # ── RSI ──────────────────────────────────────────
    rsi_period           = 14
    rsi_extreme_high     = 70   # Zona overbought
    rsi_extreme_low      = 30   # Zona oversold
    rsi_strong_high      = 75   # Para Exhaustion setup
    rsi_strong_low       = 25
    rsi_div_zone_high    = 68   # v1.1.6: 65→68 (zona divergencia bearish más estricta)
    rsi_div_zone_low     = 32   # v1.1.6: 35→32 (zona divergencia bullish más estricta)
    
    # ── Divergencia ──────────────────────────────────
    divergence_lookback  = 30   # Velas H1 hacia atrás
    swing_strength       = 3    # Velas a cada lado para ser swing point
    min_bars_between     = 5    # Min separación entre los 2 extremos
    max_bars_between     = 25   # Max separación
    
    # v1.1.8/v1.1.9: Tope máximo de distancia desde el swing del setup hasta el precio actual
    # Si el precio ya rebotó más de N×ATR desde el swing → señal "stale", no entrar
    max_entry_distance_atr = 2.5  # v1.1.9: 1.5→2.5 (1.5 era demasiado estricto)
    
    # ── Turtle Soup ──────────────────────────────────
    turtle_lookback      = 20   # 20-bar extreme (clásico Raschke)
    
    # ── Vela de reversión ────────────────────────────
    pin_bar_wick_ratio   = 2.0  # Wick = 2x cuerpo mínimo
    pin_bar_body_max     = 0.35 # Cuerpo <= 35% del rango total
    
    # ── Soporte/Resistencia ──────────────────────────
    sr_lookback          = 50   # Velas para detectar pivots
    sr_proximity_atr     = 1.0  # Distancia a S/R en ATR
    use_ema_as_sr        = True # EMA50/200 como S/R adicional
    
    # ── ATR (para stops dinámicos) ───────────────────
    atr_period           = 14
    # sl_atr_mult definido arriba en MODE (DEMO=1.2, REAL=1.5)
    
    # ── Take Profit ──────────────────────────────────
    # tp1/tp2_r_multiple definidos arriba en MODE
    tp1_close_pct        = 0.5   # 50% del lote en TP1
    
    # ════════════════════════════════════════════════════
    # v1.1.0 — PROFIT LOCKER (gestión escalonada)
    # ════════════════════════════════════════════════════
    
    # Nivel 1: BE temprano
    breakeven_r_trigger  = 0.5   # FIX v1.1.0: 1.0→0.5 (proteger ANTES)
    breakeven_buffer_pts = 10    # 10 puntos por encima de entry
    
    # Nivel 2: Lock progresivo después de TP1
    # SL_lock_levels: (r_alcanzado, r_a_asegurar)
    # Ejemplo: cuando alcance 1.5R → SL en +0.5R asegurado
    profit_lock_levels = [
        (1.5,  0.5),   # Al alcanzar 1.5R → SL asegura 0.5R
        (2.0,  1.0),   # Al alcanzar 2.0R → SL asegura 1.0R
        (2.5,  1.5),   # Al alcanzar 2.5R → SL asegura 1.5R
        (3.0,  2.0),   # Al alcanzar 3.0R → SL asegura 2.0R
    ]
    
    # Nivel 2b: DYNAMIC PROFIT LOCK (NUEVO v1.1.7 — extendido v1.1.14)
    # Basado en el PEAK flotante alcanzado, asegura un % del pico.
    # Se evalúa SIEMPRE — convive con profit_lock_levels (se usa el SL más favorable).
    # Tabla: (peak_R alcanzado, fracción del peak a asegurar)
    #
    # v1.1.14: bajamos el umbral mínimo de 1.0R a 0.5R y agregamos escalones
    # intermedios. Antes había un AGUJERO entre BE (activado a 0.5R) y dynamic
    # lock (activado a 1.0R): operaciones que alcanzaban 0.7-0.9R quedaban
    # protegidas solo en BE y cerraban en ~$0. Caso real (miércoles 20/05):
    # 4 trades cerrados en BE con avg +$0.83 vs backtest predicho +$24.
    dynamic_lock_enabled = True
    dynamic_lock_min_r   = 0.5   # v1.1.14: 1.0→0.5 (cubrir el agujero BE→1R)
    dynamic_lock_table = [
        # (peak_R_minimo, fracción_del_peak_a_asegurar)
        (0.5,  0.20),   # v1.1.14 NUEVO: peak 0.5R → asegura 0.10R
        (0.7,  0.25),   # v1.1.14 NUEVO: peak 0.7R → asegura 0.175R
        (1.0,  0.30),
        (1.5,  0.50),
        (2.0,  0.60),
        (3.0,  0.65),
        (4.0,  0.70),
        (5.0,  0.75),
        (6.0,  0.80),
        (8.0,  0.85),
    ]
    
    # v1.1.22: SMART PROFIT LOCK
    # Cierre al MERCADO si retroceso desde peak supera umbral escalonado.
    # Consulta últimas 5 velas M1 para decidir si esperar o cerrar.
    smart_lock_enabled = True
    smart_lock_grace_minutes = 5      # Si contexto favorable → esperar 5 min
    smart_lock_grace_min_ctx_score = 3  # Score mínimo 3/4 para activar gracia
    
    # Nivel 3: TP EXTENDER (¡NUEVO en v1.1.0!)
    # Cuando el precio llega cerca del TP y el momentum sigue → extender TP
    tp_extend_enabled         = True
    tp_extend_trigger_pct     = 0.90   # Si llegó al 90% del TP
    tp_extend_amount_r        = 1.5    # Extiende TP otro 1.5R
    tp_extend_max_count       = 3      # Máximo 3 extensiones por operación
    # Condición: RSI debe seguir confirmando el movimiento
    tp_extend_rsi_threshold   = 50.0   # SELL: RSI<50, BUY: RSI>50 para extender
    
    # Nivel 4: Trailing ATR (después de TP1)
    trailing_enabled     = True
    trailing_atr_mult    = 1.5  # Trailing a 1.5 ATR del precio
    
    # ── Filtro horario ───────────────────────────────
    # operate_start_hour/operate_end_hour definidos arriba en MODE
    skip_friday_after    = 21   # Viernes 21:00 UTC = forex cierra
    
    # ── Operación ────────────────────────────────────
    scan_seconds         = 30   # H1: cada 30s es suficiente
    
    # ── Símbolos (FIX v1.0.6: lista expandida 45+ instrumentos) ────
    # Exness MT5 ofrece 200+ instrumentos. Lista curada de los más líquidos
    # y operables para divergencias en H1.
    symbols = [
        # === MAJORS (7) ===
        "EURUSDm", "GBPUSDm", "USDJPYm", "USDCHFm",
        "USDCADm", "AUDUSDm", "NZDUSDm",
        
        # === JPY CROSSES (6) - excelentes para divergencias ===
        "EURJPYm", "GBPJPYm", "AUDJPYm", "CADJPYm", "NZDJPYm", "CHFJPYm",
        
        # === EUR CROSSES (5) ===
        "EURGBPm", "EURAUDm", "EURNZDm", "EURCADm", "EURCHFm",
        
        # === GBP CROSSES (4) ===
        "GBPAUDm", "GBPNZDm", "GBPCADm", "GBPCHFm",
        
        # === OTROS CROSSES (4) ===
        "AUDCADm", "AUDCHFm", "AUDNZDm", "NZDCADm",
        
        # === EXOTIC PAIRS REMOVIDOS v1.0.9 ===
        # USDMXN/USDZAR/USDSGD tienen spreads de 3000+ pts en demo
        # El filtro de spread los bloquea siempre → no aportan valor
        
        # === ÍNDICES GLOBALES (6) ===
        "DE30m",      # DAX (Alemania)
        "UK100m",     # FTSE (Reino Unido)
        "US500m",     # S&P 500
        "FRA40m",     # CAC 40 (Francia)
        "JP225m",     # NIKKEI 225 (Japón)
        "AUS200m",    # ASX 200 (Australia)
        
        # === METALES (5) ===
        "XAUUSDm",    # Oro vs USD
        "XAGUSDm",    # Plata vs USD
        "XAUEURm",    # Oro vs EUR
        "XAUGBPm",    # Oro vs GBP
        "XAUAUDm",    # Oro vs AUD
        
        # === ENERGÍAS (3) ===
        "USOILm",     # Crude Oil
        "UKOILm",     # Brent Oil
        "XNGUSDm",    # Natural Gas
        
        # NOTA: El bot auto-detecta cuáles están disponibles en tu cuenta
        # y descarta los que no existen sin crash.
        # NOTA: Cripto (BTCUSD/ETHUSD) excluida por slippage destructivo
    ]


# ═══════════════════════════════════════════════════════════════════════════
#  LOGGING
# ═══════════════════════════════════════════════════════════════════════════

os.makedirs("Logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
    handlers=[
        logging.FileHandler("Logs/divergence_hunter.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger("DH")


# ═══════════════════════════════════════════════════════════════════════════
#  BOT PRINCIPAL
# ═══════════════════════════════════════════════════════════════════════════

class DivergenceHunterBot:
    def __init__(self, cfg: Config):
        self.cfg = cfg
        self._last_bar: Dict[str, int] = {}
        self._tp1_hit: Dict[int, bool] = {}
        self._tp_extensions: Dict[int, int] = {}
        self._last_trade_per_symbol: Dict[str, float] = {}
        self._dd_pause_until: float = 0.0
        self._daily_loss_acumulado: float = 0.0
        self._initial_balance: float = 0.0
        self._dia_actual: str = ""
        # NEW v1.1.2: Adaptive risk + smart exit tracking
        self._consecutive_losses: int = 0
        self._consecutive_wins: int = 0
        self._current_risk_pct: float = cfg.risk_pct_base
        self._position_max_adverse: Dict[int, float] = {}  # ticket -> peor pérdida vista
        self._position_max_favorable: Dict[int, float] = {}  # ticket -> mejor ganancia vista
        # v1.1.22: Smart Profit Lock — período de gracia por ticket
        self._smart_lock_grace: Dict[int, int] = {}  # ticket -> timestamp hasta cuándo esperar
        # v1.1.22: tracking de motivo de cierre detallado
        self._close_reasons: Dict[int, str] = {}  # ticket -> motivo explícito
        self._closed_tickets_seen: set = set()  # para tracking de cierres
        
        # ════════════════════════════════════════════════
        # NEW v1.1.15: TRADE JOURNAL (metadata para análisis)
        # ════════════════════════════════════════════════
        # CSV que registra por cada trade abierto:
        #   - Snapshot del contexto de mercado al abrir
        # Y al cerrar:
        #   - Resultado y trayectoria
        # Útil para análisis offline y entrenamiento del scoring dinámico.
        self._journal_path = "logs/trade_journal.csv"
        self._trade_metadata: Dict[int, Dict] = {}  # ticket -> metadata al abrir
        self._init_journal()

    # ══════════════════════════════════════════════════════════════════
    #  TRADE JOURNAL — Persistencia de metadata para análisis posterior
    # ══════════════════════════════════════════════════════════════════
    
    def _init_journal(self):
        """Crea el archivo CSV si no existe, con headers."""
        import csv
        import os
        try:
            os.makedirs(os.path.dirname(self._journal_path), exist_ok=True)
        except Exception:
            pass
        
        if not os.path.exists(self._journal_path):
            try:
                with open(self._journal_path, "w", newline="", encoding="utf-8") as f:
                    w = csv.writer(f)
                    w.writerow([
                        # Identificación
                        "ticket", "symbol", "direction", "setup_type",
                        # Tiempos
                        "open_time_utc", "close_time_utc", "duration_min",
                        # Precios y SL/TP
                        "entry", "sl_initial", "tp", "close_price",
                        "volume", "risk_usd_intended", "pnl_usd",
                        # Contexto de mercado al ABRIR (features para scoring)
                        "rsi_swing", "rsi_at_open", "atr_at_open",
                        "atr_ratio_vs_50",     # ATR actual / promedio 50 → expansión/contracción
                        "h4_trend",            # bull / bear / neutral
                        "h4_aligned",          # 1 si H4 va a favor, 0 contra
                        "h4_would_block",      # v1.1.20: 1 si v1.1.18 H4 filter habría bloqueado (incluye TURTLE_SOUP)
                        "near_sr_distance_atr", # distancia al S/R en múltiplos ATR
                        "global_direction_pct", # % de pares en misma dirección H1 (0-100)
                        "hour_utc", "session",  # asian / london / overlap / ny / quiet
                        "spread_pts_at_open",
                        # Trayectoria del trade
                        "peak_r", "max_adverse_r",
                        # Resultado
                        "close_reason",         # TP_HIT / SL_HIT / MAE / TIME_STOP / LOCK / etc.
                        "win",                  # 1 si pnl > 0, 0 si no
                    ])
                log.info(f"📔 Trade journal inicializado: {self._journal_path}")
            except Exception as e:
                log.warning(f"⚠️  No se pudo crear trade journal: {e}")
    
    def _capture_open_metadata(self, ticket: int, symbol: str, direction: str,
                                setup_type: str, entry: float, sl: float, tp: float,
                                volume: float, risk_usd: float,
                                df: pd.DataFrame, rsi: pd.Series, atr: float,
                                setup: Dict):
        """Captura el snapshot del contexto al abrir el trade."""
        try:
            # v1.1.17: usar timezone-aware (utcnow() deprecated en Python 3.12+)
            now = datetime.now(timezone.utc).replace(tzinfo=None)
            hour_utc = now.hour
            
            # Sesión por hora UTC
            if 0 <= hour_utc < 7:
                session = "asian"
            elif 7 <= hour_utc < 12:
                session = "london"
            elif 12 <= hour_utc < 17:
                session = "overlap"
            elif 17 <= hour_utc < 22:
                session = "ny"
            else:
                session = "quiet"
            
            # ATR ratio (actual vs últimas 50 velas)
            atr_ratio_vs_50 = 1.0
            try:
                if len(df) >= 50:
                    atr_series = (df['high'] - df['low']).rolling(50).mean()
                    avg_atr_50 = atr_series.iloc[-1]
                    if avg_atr_50 > 0:
                        atr_ratio_vs_50 = atr / avg_atr_50
            except Exception:
                pass
            
            # H4 trend
            h4_trend = "neutral"
            h4_aligned = 0
            h4_would_block = 0  # v1.1.20: ¿v1.1.18 habría bloqueado este trade?
            try:
                h4_check = self._check_h4_alignment(symbol, direction)
                if h4_check is True:
                    h4_aligned = 1
                    h4_trend = "aligned"
                elif h4_check is False:
                    h4_aligned = 0
                    h4_trend = "against"
                    h4_would_block = 1  # v1.1.18 habría bloqueado (TURTLE incluido)
            except Exception:
                pass
            
            # Distancia al S/R más cercano (en ATR)
            near_sr_distance_atr = -1.0
            try:
                price = df.iloc[-1]['close']
                # Soportes/Resistencias simples: máximos y mínimos de últimas 50 velas
                recent = df.iloc[-50:]
                if direction == "BUY":
                    # Soporte abajo del precio
                    sr_level = recent['low'].min()
                else:
                    sr_level = recent['high'].max()
                if atr > 0:
                    near_sr_distance_atr = abs(price - sr_level) / atr
            except Exception:
                pass
            
            # Global direction pct (placeholder — requiere implementación con todos los pares)
            global_direction_pct = -1.0
            
            # RSI swing del setup
            rsi_swing = setup.get('rsi2', setup.get('rsi', float(rsi.iloc[-1])))
            rsi_at_open = float(rsi.iloc[-1])
            
            # Spread actual
            spread_pts = 0.0
            try:
                tick = mt5.symbol_info_tick(symbol)
                sym_info = mt5.symbol_info(symbol)
                if tick and sym_info and sym_info.point > 0:
                    spread_pts = (tick.ask - tick.bid) / sym_info.point
            except Exception:
                pass
            
            self._trade_metadata[ticket] = {
                "ticket": ticket,
                "symbol": symbol,
                "direction": direction,
                "setup_type": setup_type,
                "open_time_utc": now.strftime("%Y-%m-%d %H:%M:%S"),
                "entry": entry,
                "sl_initial": sl,
                "tp": tp,
                "volume": volume,
                "risk_usd_intended": risk_usd,
                "rsi_swing": float(rsi_swing),
                "rsi_at_open": float(rsi_at_open),
                "atr_at_open": float(atr),
                "atr_ratio_vs_50": float(atr_ratio_vs_50),
                "h4_trend": h4_trend,
                "h4_aligned": h4_aligned,
                "h4_would_block": h4_would_block,  # v1.1.20
                "near_sr_distance_atr": float(near_sr_distance_atr),
                "global_direction_pct": float(global_direction_pct),
                "hour_utc": hour_utc,
                "session": session,
                "spread_pts_at_open": float(spread_pts),
                "_open_timestamp": now.timestamp(),
            }
        except Exception as e:
            log.warning(f"⚠️  Error capturando metadata del ticket {ticket}: {e}")
    
    def _record_close(self, ticket: int, close_price: float, pnl_usd: float,
                       close_reason: str):
        """Escribe la fila completa del trade en el CSV al cerrarse."""
        import csv
        
        if ticket not in self._trade_metadata:
            return  # No tenemos metadata (puede ser un trade heredado)
        
        try:
            meta = self._trade_metadata[ticket]
            # v1.1.17: usar timezone-aware (utcnow() deprecated en Python 3.12+)
            now = datetime.now(timezone.utc).replace(tzinfo=None)
            duration_min = (now.timestamp() - meta["_open_timestamp"]) / 60.0
            
            # Peak R y max adverse R del tracking interno
            # v1.1.22 FIX: _position_max_favorable y _position_max_adverse YA guardan
            # valores en R-multiples (current_r = current_profit_pts / initial_risk).
            # NO dividir nuevamente por risk_usd_intended (eso era el bug v1.1.15-21).
            peak_r_multiple = self._position_max_favorable.get(ticket, 0.0)
            adverse_r_multiple = self._position_max_adverse.get(ticket, 0.0)
            
            # Si el close_reason explícito ya fue guardado, usarlo (más informativo)
            close_reason_final = self._close_reasons.get(ticket, close_reason)
            
            win = 1 if pnl_usd > 0 else 0
            
            with open(self._journal_path, "a", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow([
                    meta["ticket"], meta["symbol"], meta["direction"], meta["setup_type"],
                    meta["open_time_utc"], now.strftime("%Y-%m-%d %H:%M:%S"),
                    f"{duration_min:.1f}",
                    f"{meta['entry']:.5f}", f"{meta['sl_initial']:.5f}",
                    f"{meta['tp']:.5f}", f"{close_price:.5f}",
                    f"{meta['volume']:.3f}", f"{meta['risk_usd_intended']:.2f}",
                    f"{pnl_usd:.2f}",
                    f"{meta['rsi_swing']:.2f}", f"{meta['rsi_at_open']:.2f}",
                    f"{meta['atr_at_open']:.5f}", f"{meta['atr_ratio_vs_50']:.3f}",
                    meta["h4_trend"], meta["h4_aligned"],
                    meta.get("h4_would_block", 0),  # v1.1.20
                    f"{meta['near_sr_distance_atr']:.2f}",
                    f"{meta['global_direction_pct']:.1f}",
                    meta["hour_utc"], meta["session"],
                    f"{meta['spread_pts_at_open']:.1f}",
                    f"{peak_r_multiple:.2f}", f"{adverse_r_multiple:.2f}",
                    close_reason_final, win,
                ])
            
            # Cleanup
            del self._trade_metadata[ticket]
            self._close_reasons.pop(ticket, None)
        except Exception as e:
            log.warning(f"⚠️  Error escribiendo journal para ticket {ticket}: {e}")

    # ──────────────────────────────────────────────────
    #  CONEXIÓN MT5
    # ──────────────────────────────────────────────────
    
    def _connect(self) -> bool:
        """
        Conexión robusta a MT5. Intenta múltiples métodos.
        FIX v1.0.3: Si initialize con credenciales falla, prueba sin credenciales
        (usa el MT5 que ya está abierto y logueado).
        """
        # Cerrar cualquier conexión previa
        mt5.shutdown()
        time.sleep(0.5)
        
        # MÉTODO 1: initialize sin parámetros (usa MT5 ya abierto y logueado)
        log.info("🔌 Intentando conectar a MT5 (método 1: usa sesión actual)...")
        if mt5.initialize():
            info = mt5.account_info()
            if info is not None and info.login == self.cfg.login:
                self._initial_balance = info.balance
                log.info(f"✅ Conectado: #{info.login} | Balance: ${info.balance:.2f} | "
                         f"Equity: ${info.equity:.2f}")
                self._activate_symbols()
                return True
            else:
                actual_login = info.login if info else "ninguno"
                log.warning(f"⚠️  MT5 conectado pero a otra cuenta ({actual_login}), no a {self.cfg.login}")
                mt5.shutdown()
                time.sleep(0.5)
        
        # MÉTODO 2: initialize con path + login después
        log.info("🔌 Intentando conectar a MT5 (método 2: con path)...")
        if mt5.initialize(path=self.cfg.mt5_path):
            if mt5.login(self.cfg.login, self.cfg.password, self.cfg.server):
                info = mt5.account_info()
                if info:
                    self._initial_balance = info.balance
                    log.info(f"✅ Conectado: #{info.login} | Balance: ${info.balance:.2f}")
                    self._activate_symbols()
                    return True
            mt5.shutdown()
            time.sleep(0.5)
        
        # MÉTODO 3: initialize con todo en un paso
        log.info("🔌 Intentando conectar a MT5 (método 3: full credentials)...")
        if mt5.initialize(
            path=self.cfg.mt5_path,
            login=self.cfg.login,
            password=self.cfg.password,
            server=self.cfg.server
        ):
            info = mt5.account_info()
            if info:
                self._initial_balance = info.balance
                log.info(f"✅ Conectado: #{info.login} | Balance: ${info.balance:.2f}")
                self._activate_symbols()
                return True
        
        # Todos fallaron
        error = mt5.last_error()
        log.error(f"❌ No se pudo conectar a MT5 después de 3 intentos")
        log.error(f"   Último error: {error}")
        log.error(f"   Login esperado: {self.cfg.login}")
        log.error(f"   Server: {self.cfg.server}")
        log.error(f"   Verifica que MT5 esté abierto y logueado en esta cuenta exacta")
        return False
    
    def _activate_symbols(self):
        """
        Activa los símbolos configurados en MT5.
        FIX v1.0.6: Filtra automáticamente los no disponibles y actualiza la lista
        para evitar errores en scan loops.
        """
        active = []
        failed = []
        for sym in self.cfg.symbols:
            if mt5.symbol_select(sym, True):
                # Verificar que tenga tick válido
                tick = mt5.symbol_info_tick(sym)
                if tick and tick.bid > 0:
                    active.append(sym)
                else:
                    failed.append(f"{sym}(no tick)")
            else:
                failed.append(sym)
        
        # FIX v1.0.6: Actualizar lista de símbolos solo con los disponibles
        self.cfg.symbols = active
        
        log.info(f"📊 Símbolos activos: {len(active)} / Solicitados: {len(active)+len(failed)}")
        if failed:
            log.warning(f"⚠️  No disponibles ({len(failed)}): {', '.join(failed[:8])}{'...' if len(failed)>8 else ''}")
        log.info(f"✅ Operando: {', '.join(active[:10])}{'...' if len(active)>10 else ''}")

    # ──────────────────────────────────────────────────
    #  UTILIDADES DE DATOS
    # ──────────────────────────────────────────────────
    
    def _get_df(self, symbol: str, n: int = 200) -> Optional[pd.DataFrame]:
        """Obtiene DataFrame con velas H1."""
        rates = mt5.copy_rates_from_pos(symbol, self.cfg.timeframe, 0, n)
        if rates is None or len(rates) < n:
            return None
        df = pd.DataFrame(rates)
        df["time"] = pd.to_datetime(df["time"], unit="s")
        return df

    def _calc_rsi(self, df: pd.DataFrame, period: int = 14) -> pd.Series:
        """Cálculo de RSI estándar."""
        delta = df["close"].diff()
        gain = delta.where(delta > 0, 0.0)
        loss = -delta.where(delta < 0, 0.0)
        avg_gain = gain.ewm(alpha=1/period, adjust=False).mean()
        avg_loss = loss.ewm(alpha=1/period, adjust=False).mean()
        rs = avg_gain / avg_loss.replace(0, 1e-10)
        return 100 - (100 / (1 + rs))

    def _calc_atr(self, df: pd.DataFrame, period: int = 14) -> float:
        """Cálculo de ATR."""
        h = df["high"]
        l = df["low"]
        c = df["close"].shift(1)
        tr = pd.concat([h - l, (h - c).abs(), (l - c).abs()], axis=1).max(axis=1)
        return float(tr.rolling(period).mean().iloc[-1])

    def _calc_ema(self, df: pd.DataFrame, period: int) -> pd.Series:
        return df["close"].ewm(span=period, adjust=False).mean()

    # ──────────────────────────────────────────────────
    #  v1.1.21: AJUSTES DINÁMICOS POR CONTEXTO
    # ──────────────────────────────────────────────────
    
    def _get_dynamic_tp_multiplier(self, sig: Dict) -> float:
        """
        v1.1.21: TP multiplier dinámico según ATR expansion ratio.
        
        Lógica:
        - ATR muy expandiéndose (>1.3) → TP a 4R: apuntar a explosión
        - ATR estable/expandiéndose (1.0-1.3) → TP a 3R (default actual)
        - ATR contrayendo (<1.0) → TP a 2R: salir antes en chop
        
        Captura la idea: cuando el mercado tiene momentum, dejar correr más;
        cuando está sin volatilidad, contentarse con menos.
        """
        try:
            df = sig.get("df")
            atr = sig.get("atr", 0)
            if df is None or atr <= 0 or len(df) < 50:
                return self.cfg.tp2_r_multiple  # default
            
            atr_series = (df['high'] - df['low']).rolling(50).mean()
            avg_atr_50 = atr_series.iloc[-1]
            if avg_atr_50 <= 0:
                return self.cfg.tp2_r_multiple
            
            atr_ratio = atr / avg_atr_50
            
            if atr_ratio >= 1.3:
                mult = 4.0
                reason = f"ATR ratio {atr_ratio:.2f} ≥1.3 — explosión potencial"
            elif atr_ratio >= 1.0:
                mult = self.cfg.tp2_r_multiple  # 3.0 default
                reason = f"ATR ratio {atr_ratio:.2f} en rango normal"
            else:
                mult = 2.0
                reason = f"ATR ratio {atr_ratio:.2f} <1.0 — chop, salir antes"
            
            log.info(f"🎚️  [{sig['symbol']}] TP dinámico: {mult:.1f}R — {reason}")
            return mult
        except Exception as e:
            log.debug(f"_get_dynamic_tp_multiplier error: {e}")
            return self.cfg.tp2_r_multiple
    
    def _analyze_continuation_context(self, position) -> int:
        """
        v1.1.22: Analiza últimas 5 velas M1 para determinar si vale esperar.
        
        Score 0-4:
        +1 si última vela M1 cerró a favor de la operación
        +1 si volumen creciente en últimas 3 velas
        +1 si precio está cerca del peak (<15% lejos)
        +1 si EMA5 M5 tiene pendiente a favor
        
        Si score >= 3: contexto favorable, dar gracia
        Si score < 3: contexto débil, cerrar ya
        """
        try:
            symbol = position.symbol
            is_buy = (position.type == 0)
            
            # Velas M1 (últimas 5)
            rates_m1 = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M1, 0, 5)
            # Velas M5 (últimas 10 para EMA5)
            rates_m5 = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M5, 0, 10)
            
            if rates_m1 is None or len(rates_m1) < 3:
                return 2  # neutral si no hay data
            
            score = 0
            
            # 1) Última vela M1 a favor
            last_m1 = rates_m1[-1]
            if is_buy and last_m1['close'] > last_m1['open']:
                score += 1
            elif not is_buy and last_m1['close'] < last_m1['open']:
                score += 1
            
            # 2) Volumen creciente últimas 3
            if len(rates_m1) >= 3:
                vols = [r['tick_volume'] for r in rates_m1[-3:]]
                if vols[2] > vols[1] > vols[0]:
                    score += 1
            
            # 3) Precio cerca del peak
            current_price = mt5.symbol_info_tick(symbol).bid if not is_buy else mt5.symbol_info_tick(symbol).ask
            entry = position.price_open
            
            # Convertir peak_r (en R) a distancia absoluta
            peak_r = self._position_max_favorable.get(position.ticket, 0.0)
            initial_risk = abs(entry - position.sl) if position.sl > 0 else 0
            
            if initial_risk > 0 and peak_r > 0:
                peak_distance = initial_risk * peak_r
                if is_buy:
                    peak_price = entry + peak_distance
                    distance_from_peak = abs(peak_price - current_price)
                else:
                    peak_price = entry - peak_distance
                    distance_from_peak = abs(current_price - peak_price)
                
                # ¿A < 15% del peak en distancia?
                if peak_distance > 0 and distance_from_peak / peak_distance < 0.15:
                    score += 1
            
            # 4) EMA5 M5 con pendiente a favor
            if rates_m5 is not None and len(rates_m5) >= 5:
                closes = pd.Series([r['close'] for r in rates_m5])
                ema5 = closes.ewm(span=5, adjust=False).mean()
                slope = ema5.iloc[-1] - ema5.iloc[-3] if len(ema5) >= 3 else 0
                if is_buy and slope > 0:
                    score += 1
                elif not is_buy and slope < 0:
                    score += 1
            
            return score
        except Exception as e:
            log.debug(f"_analyze_continuation_context error: {e}")
            return 2  # neutral en caso de error
    
    def _close_position_at_market(self, position, reason: str = ""):
        """v1.1.22: Cierre inmediato al precio de mercado."""
        try:
            tick = mt5.symbol_info_tick(position.symbol)
            if not tick:
                log.warning(f"⚠️  [{position.symbol}] No tick para cierre — skip")
                return
            
            if position.type == 0:  # BUY → vender al bid
                close_price = tick.bid
                order_type = mt5.ORDER_TYPE_SELL
            else:  # SELL → comprar al ask
                close_price = tick.ask
                order_type = mt5.ORDER_TYPE_BUY
            
            request = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": position.symbol,
                "volume": position.volume,
                "type": order_type,
                "position": position.ticket,
                "price": close_price,
                "deviation": 20,
                "magic": getattr(self.cfg, 'magic_number', 0),
                "comment": "smart_lock_close",
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }
            
            result = mt5.order_send(request)
            if result and result.retcode == mt5.TRADE_RETCODE_DONE:
                profit_est = (close_price - position.price_open) * position.volume * \
                             (1 if position.type == 0 else -1)
                log.info(f"{reason} | [{position.symbol}] CERRADA al mercado @ {close_price:.5f}")
                # v1.1.22: marcar motivo para el journal
                self._close_reasons[position.ticket] = reason
                # Limpiar tracking
                self._smart_lock_grace.pop(position.ticket, None)
            else:
                err = result.comment if result else "no result"
                log.warning(f"❌ [{position.symbol}] Falla cierre smart_lock: {err}")
        except Exception as e:
            log.warning(f"⚠️  _close_position_at_market error: {e}")
    
    def _get_dynamic_cooldown_minutes(self) -> int:
        """
        v1.1.21: Cooldown anti-cluster dinámico según sesión activa (UTC).
        
        Sesiones activas (overlap, NY, London open) → cooldown corto.
        Sesiones quiet (asian late, weekend approach) → cooldown largo.
        
        No cambia max_trades ni filtros, solo el espaciado entre aperturas.
        """
        try:
            now = datetime.now(timezone.utc).replace(tzinfo=None)
            hour = now.hour
            
            # Mapeo de cooldowns por hora UTC
            if 13 <= hour < 17:
                # Overlap London/NY — sesión más activa
                return 5
            elif 8 <= hour < 13:
                # London open — activa
                return 8
            elif 17 <= hour < 21:
                # NY sola — moderada
                return 10
            elif 0 <= hour < 7:
                # Asia activa (incluye apertura JPY de lunes)
                return 15
            else:
                # Quiet zones (21-24, 7-8 transición)
                return 20
        except Exception:
            return self.cfg.min_minutes_between_trades  # fallback al config

    # ──────────────────────────────────────────────────
    #  DETECCIÓN DE SWING POINTS
    # ──────────────────────────────────────────────────
    
    def _find_swing_highs(self, df: pd.DataFrame, strength: int = 3) -> List[int]:
        """Encuentra índices de swing highs (pico local)."""
        highs = df["high"].values
        swings = []
        for i in range(strength, len(highs) - strength):
            window = highs[i-strength:i+strength+1]
            if highs[i] == max(window) and highs[i] > highs[i-1]:
                swings.append(i)
        return swings

    def _find_swing_lows(self, df: pd.DataFrame, strength: int = 3) -> List[int]:
        """Encuentra índices de swing lows (valle local)."""
        lows = df["low"].values
        swings = []
        for i in range(strength, len(lows) - strength):
            window = lows[i-strength:i+strength+1]
            if lows[i] == min(window) and lows[i] < lows[i-1]:
                swings.append(i)
        return swings

    # ──────────────────────────────────────────────────
    #  DETECCIÓN DE DIVERGENCIA RSI
    # ──────────────────────────────────────────────────
    
    def _detect_divergence(self, df: pd.DataFrame, rsi: pd.Series) -> Optional[Dict]:
        """
        Detecta divergencia Class A (regular) en últimas N velas.
        
        Returns:
            None si no hay divergencia, o dict con detalles.
        """
        lookback = self.cfg.divergence_lookback
        recent = df.iloc[-lookback:].reset_index(drop=True)
        rsi_recent = rsi.iloc[-lookback:].reset_index(drop=True)
        
        # Buscar swing highs y lows en la ventana
        swing_highs = self._find_swing_highs(recent, self.cfg.swing_strength)
        swing_lows = self._find_swing_lows(recent, self.cfg.swing_strength)
        
        # ── BEARISH DIVERGENCE: 2 highs, price up, RSI down ──
        if len(swing_highs) >= 2:
            sh1, sh2 = swing_highs[-2], swing_highs[-1]
            bars_between = sh2 - sh1
            
            if (self.cfg.min_bars_between <= bars_between <= self.cfg.max_bars_between):
                price_h1 = recent["high"].iloc[sh1]
                price_h2 = recent["high"].iloc[sh2]
                rsi_h1 = rsi_recent.iloc[sh1]
                rsi_h2 = rsi_recent.iloc[sh2]
                
                # v1.1.6 FIX: Class A: precio HH, RSI LH, y el SEGUNDO swing
                # (el reciente, donde vamos a tradear) debe estar en sobrecompra
                if (price_h2 > price_h1 and rsi_h2 < rsi_h1 and 
                    rsi_h2 >= self.cfg.rsi_div_zone_high):
                    
                    return {
                        "type": "DIVERGENCE",
                        "direction": "SELL",
                        "swing1_idx": sh1,
                        "swing2_idx": sh2,
                        "price1": price_h1,
                        "price2": price_h2,
                        "rsi1": rsi_h1,
                        "rsi2": rsi_h2,
                        "strength": "CLASS_A" if rsi_h1 >= 70 else "CLASS_B"
                    }
        
        # ── BULLISH DIVERGENCE: 2 lows, price down, RSI up ──
        if len(swing_lows) >= 2:
            sl1, sl2 = swing_lows[-2], swing_lows[-1]
            bars_between = sl2 - sl1
            
            if (self.cfg.min_bars_between <= bars_between <= self.cfg.max_bars_between):
                price_l1 = recent["low"].iloc[sl1]
                price_l2 = recent["low"].iloc[sl2]
                rsi_l1 = rsi_recent.iloc[sl1]
                rsi_l2 = rsi_recent.iloc[sl2]
                
                # v1.1.6 FIX: Class A: precio LL, RSI HL, y el SEGUNDO swing
                # (el reciente, donde vamos a tradear) debe estar en sobreventa
                if (price_l2 < price_l1 and rsi_l2 > rsi_l1 and 
                    rsi_l2 <= self.cfg.rsi_div_zone_low):
                    
                    return {
                        "type": "DIVERGENCE",
                        "direction": "BUY",
                        "swing1_idx": sl1,
                        "swing2_idx": sl2,
                        "price1": price_l1,
                        "price2": price_l2,
                        "rsi1": rsi_l1,
                        "rsi2": rsi_l2,
                        "strength": "CLASS_A" if rsi_l1 <= 30 else "CLASS_B"
                    }
        
        return None

    # ──────────────────────────────────────────────────
    #  DETECCIÓN DE TURTLE SOUP (Raschke)
    # ──────────────────────────────────────────────────
    
    def _detect_turtle_soup(self, df: pd.DataFrame, rsi: pd.Series) -> Optional[Dict]:
        """
        Falso breakout del 20-bar extreme.
        
        BEARISH: Vela actual hizo new HIGH de 20 bars pero cerró DENTRO del rango previo
        BULLISH: Vela actual hizo new LOW de 20 bars pero cerró DENTRO del rango previo
        """
        lookback = self.cfg.turtle_lookback
        if len(df) < lookback + 5:
            return None
        
        last = df.iloc[-1]
        prev_window = df.iloc[-lookback-1:-1]  # Las 20 velas previas a la actual
        
        prev_high = prev_window["high"].max()
        prev_low = prev_window["low"].min()
        
        # BEARISH Turtle Soup
        if last["high"] > prev_high and last["close"] < prev_high:
            # Falso breakout alcista
            if rsi.iloc[-1] >= self.cfg.rsi_div_zone_high:
                return {
                    "type": "TURTLE_SOUP",
                    "direction": "SELL",
                    "breakout_level": prev_high,
                    "extreme": last["high"],
                    "rsi": rsi.iloc[-1]
                }
        
        # BULLISH Turtle Soup
        if last["low"] < prev_low and last["close"] > prev_low:
            # Falso breakout bajista
            if rsi.iloc[-1] <= self.cfg.rsi_div_zone_low:
                return {
                    "type": "TURTLE_SOUP",
                    "direction": "BUY",
                    "breakout_level": prev_low,
                    "extreme": last["low"],
                    "rsi": rsi.iloc[-1]
                }
        
        return None

    # ──────────────────────────────────────────────────
    #  DETECCIÓN DE EXHAUSTION REVERSAL
    # ──────────────────────────────────────────────────
    
    def _detect_exhaustion(self, df: pd.DataFrame, rsi: pd.Series) -> Optional[Dict]:
        """
        RSI extremo (>75 o <25) + pin bar de reversión.
        """
        rsi_now = float(rsi.iloc[-1])
        last = df.iloc[-1]
        
        # Verificar pin bar
        is_pin, pin_dir = self._is_pin_bar(last)
        if not is_pin:
            return None
        
        # BEARISH: RSI muy alto + pin bar bajista
        if rsi_now >= self.cfg.rsi_strong_high and pin_dir == "BEARISH":
            return {
                "type": "EXHAUSTION",
                "direction": "SELL",
                "rsi": rsi_now,
                "pin_extreme": last["high"]
            }
        
        # BULLISH: RSI muy bajo + pin bar alcista
        if rsi_now <= self.cfg.rsi_strong_low and pin_dir == "BULLISH":
            return {
                "type": "EXHAUSTION",
                "direction": "BUY",
                "rsi": rsi_now,
                "pin_extreme": last["low"]
            }
        
        return None

    # ──────────────────────────────────────────────────
    #  DETECCIÓN DE VELAS DE REVERSIÓN
    # ──────────────────────────────────────────────────
    
    def _is_pin_bar(self, candle) -> Tuple[bool, Optional[str]]:
        """
        Detecta pin bar (vela martillo/estrella fugaz).
        Returns: (es_pin, dirección) donde dirección es "BULLISH" o "BEARISH"
        """
        o = candle["open"]
        h = candle["high"]
        l = candle["low"]
        c = candle["close"]
        
        total_range = h - l
        if total_range == 0:
            return False, None
        
        body = abs(c - o)
        upper_wick = h - max(o, c)
        lower_wick = min(o, c) - l
        
        body_ratio = body / total_range
        
        if body_ratio > self.cfg.pin_bar_body_max:
            return False, None  # Cuerpo muy grande
        
        # BULLISH pin: wick inferior grande
        if lower_wick >= body * self.cfg.pin_bar_wick_ratio and lower_wick > upper_wick * 2:
            return True, "BULLISH"
        
        # BEARISH pin: wick superior grande
        if upper_wick >= body * self.cfg.pin_bar_wick_ratio and upper_wick > lower_wick * 2:
            return True, "BEARISH"
        
        return False, None

    def _is_engulfing(self, prev_candle, curr_candle) -> Tuple[bool, Optional[str]]:
        """Detecta vela engulfing."""
        prev_body_low = min(prev_candle["open"], prev_candle["close"])
        prev_body_high = max(prev_candle["open"], prev_candle["close"])
        curr_body_low = min(curr_candle["open"], curr_candle["close"])
        curr_body_high = max(curr_candle["open"], curr_candle["close"])
        
        # Bullish engulfing
        if (prev_candle["close"] < prev_candle["open"] and  # prev bajista
            curr_candle["close"] > curr_candle["open"] and  # curr alcista
            curr_body_low < prev_body_low and curr_body_high > prev_body_high):
            return True, "BULLISH"
        
        # Bearish engulfing
        if (prev_candle["close"] > prev_candle["open"] and
            curr_candle["close"] < curr_candle["open"] and
            curr_body_low < prev_body_low and curr_body_high > prev_body_high):
            return True, "BEARISH"
        
        return False, None

    def _has_reversal_candle(self, df: pd.DataFrame, direction: str) -> bool:
        """Verifica si la última vela es de reversión en la dirección esperada."""
        if len(df) < 2:
            return False
        
        last = df.iloc[-1]
        prev = df.iloc[-2]
        
        # Check pin bar
        is_pin, pin_dir = self._is_pin_bar(last)
        if is_pin:
            if (direction == "BUY" and pin_dir == "BULLISH") or \
               (direction == "SELL" and pin_dir == "BEARISH"):
                return True
        
        # Check engulfing
        is_eng, eng_dir = self._is_engulfing(prev, last)
        if is_eng:
            if (direction == "BUY" and eng_dir == "BULLISH") or \
               (direction == "SELL" and eng_dir == "BEARISH"):
                return True
        
        return False

    # ──────────────────────────────────────────────────
    #  DETECCIÓN DE S/R
    # ──────────────────────────────────────────────────
    
    def _near_sr_level(self, df: pd.DataFrame, atr: float, direction: str) -> bool:
        """
        Verifica si el precio está cerca de un nivel S/R clave.
        Usa pivot points + EMAs como S/R.
        """
        current_price = float(df["close"].iloc[-1])
        proximity = atr * self.cfg.sr_proximity_atr
        
        # Pivots de las últimas N velas
        lookback_df = df.iloc[-self.cfg.sr_lookback:-1]  # excluye vela actual
        
        if direction == "BUY":
            # Buscar soportes cerca
            potential_supports = []
            
            # Pivot lows
            swing_lows = self._find_swing_lows(lookback_df, self.cfg.swing_strength)
            for idx in swing_lows[-5:]:  # últimos 5 swings
                potential_supports.append(lookback_df["low"].iloc[idx])
            
            # EMAs
            if self.cfg.use_ema_as_sr:
                ema50 = float(self._calc_ema(df, 50).iloc[-1])
                ema200 = float(self._calc_ema(df, 200).iloc[-1])
                if ema50 < current_price:
                    potential_supports.append(ema50)
                if ema200 < current_price:
                    potential_supports.append(ema200)
            
            # Verificar proximidad
            for sup in potential_supports:
                if abs(current_price - sup) <= proximity:
                    return True
        
        elif direction == "SELL":
            potential_resistances = []
            
            swing_highs = self._find_swing_highs(lookback_df, self.cfg.swing_strength)
            for idx in swing_highs[-5:]:
                potential_resistances.append(lookback_df["high"].iloc[idx])
            
            if self.cfg.use_ema_as_sr:
                ema50 = float(self._calc_ema(df, 50).iloc[-1])
                ema200 = float(self._calc_ema(df, 200).iloc[-1])
                if ema50 > current_price:
                    potential_resistances.append(ema50)
                if ema200 > current_price:
                    potential_resistances.append(ema200)
            
            for res in potential_resistances:
                if abs(current_price - res) <= proximity:
                    return True
        
        return False

    # ──────────────────────────────────────────────────
    #  EVALUACIÓN PRINCIPAL DE SEÑAL
    # ──────────────────────────────────────────────────
    
    def _evaluate_signal(self, symbol: str) -> Optional[Dict]:
        """
        Evalúa los 3 setups y retorna señal si pasa filtros.
        """
        df = self._get_df(symbol, n=200)
        if df is None:
            return None
        
        rsi = self._calc_rsi(df, self.cfg.rsi_period)
        atr = self._calc_atr(df, self.cfg.atr_period)
        
        # Intentar cada setup en orden de prioridad
        setup = None
        
        # 1. CLASS A DIVERGENCE (más prioritario)
        div = self._detect_divergence(df, rsi)
        if div:
            setup = div
        
        # 2. TURTLE SOUP
        if not setup:
            ts = self._detect_turtle_soup(df, rsi)
            if ts:
                setup = ts
        
        # 3. EXHAUSTION
        if not setup:
            ex = self._detect_exhaustion(df, rsi)
            if ex:
                setup = ex
        
        if not setup:
            return None
        
        direction = setup["direction"]
        setup_type = setup["type"]
        
        # v1.1.10: Log de setup detectado (pre-filtros) — útil para diagnosticar el funnel
        log.info(f"🔍 [{symbol}] SETUP detectado: {setup_type} {direction} — aplicando filtros…")
        
        # ── FILTROS DE CONFLUENCIA ──
        
        # Filtro 1: Vela de reversión (obligatoria excepto en TURTLE_SOUP que ya es reversal)
        if setup_type != "TURTLE_SOUP":
            if not self._has_reversal_candle(df, direction):
                log.info(f"📋 RECHAZO [{symbol}] {setup_type} {direction}: sin vela de reversión")
                return None
        
        # Filtro 2: Cerca de S/R (obligatorio para DIVERGENCE y EXHAUSTION)
        if setup_type in ("DIVERGENCE", "EXHAUSTION"):
            if not self._near_sr_level(df, atr, direction):
                log.info(f"📋 RECHAZO [{symbol}] {setup_type} {direction}: lejos de S/R")
                return None
        
        # ═══════════════════════════════════════════════════
        # PRE-ENTRY FILTERS v1.1.3 (Entry Quality)
        # ═══════════════════════════════════════════════════
        
        # Filtro 3 (v1.1.3 / v1.1.11 / v1.1.12):
        # Vela de confirmación obligatoria.
        # DIVERGENCE/EXHAUSTION → versión estricta (vela debe ir en la dirección).
        # TURTLE_SOUP → versión LAXA (acepta dojis e indecisas; rechaza solo si
        #   AMBAS últimas velas son fuerte contrarias = momentum claro en contra).
        #
        # Justificación v1.1.12: en v1.1.11 eximir totalmente TURTLE_SOUP causó
        # 4/4 pérdidas el primer día (abría contra el flujo inmediato). El filtro
        # laxo evita esos casos sin matar la frecuencia de señales.
        if self.cfg.require_momentum_confirm:
            if setup_type == "TURTLE_SOUP":
                if not self._check_confirmation_candle_lax(df, direction):
                    log.info(f"📋 RECHAZO [{symbol}] {setup_type} {direction}: momentum fuerte en contra (2 velas)")
                    return None
            else:
                if not self._check_confirmation_candle(df, direction):
                    log.info(f"📋 RECHAZO [{symbol}] {setup_type} {direction}: sin vela de confirmación")
                    return None
        
        # Filtro 3b (NEW v1.1.3 — v1.1.8 con tope superior): Precio en zona favorable
        # Si el precio ya superó el extremo del setup en contra → no entrar
        # Si el precio ya rebotó demasiado del swing → no entrar (v1.1.8)
        if not self._check_price_position(df, direction, setup, atr=atr):
            log.info(f"📋 RECHAZO [{symbol}] {setup_type} {direction}: precio fuera de zona o stale (>2.5×ATR del swing)")
            return None
        
        # Filtro 4 (NEW v1.1.2 — FIX v1.1.18 — v1.1.19 → v1.1.24): H4 no debe estar acelerando en contra
        # v1.1.24: REACTIVADO para TURTLE_SOUP basado en datos del journal:
        # 3 trades con H4 against: -$31.93, -$30.20, +$3.48 (BE)
        # 1 trade con H4 aligned: +$5.76 ganadora
        # La hipótesis de v1.1.19 (TURTLE_SOUP es anti-tendencia, eximir H4)
        # no se sustenta empíricamente. Todos los setups requieren H4 favorable.
        h4_would_have_blocked = False
        if self.cfg.require_h4_confirmation:
            h4_check = self._check_h4_alignment(symbol, direction)
            if h4_check is False:
                h4_would_have_blocked = True
                log.info(f"📋 RECHAZO [{symbol}] {setup_type} {direction}: H4 acelerando en contra")
                return None
        
        # Filtro 5 (NEW v1.1.18): ATR expansion
        # Solo entrar cuando la volatilidad está expandiéndose o estable.
        # ATR contrayendo = mercado lateral/chop = peor contexto para reversals.
        # Evidence del journal: 6/6 perdidas tenían ATR_ratio ≤ 1.0
        if self.cfg.require_atr_expansion:
            atr_ratio = 1.0
            try:
                if len(df) >= 50:
                    atr_series = (df['high'] - df['low']).rolling(50).mean()
                    avg_atr_50 = atr_series.iloc[-1]
                    if avg_atr_50 > 0:
                        atr_ratio = atr / avg_atr_50
            except Exception:
                atr_ratio = 1.0  # En caso de error, no bloquear
            
            if atr_ratio < self.cfg.atr_expansion_min_ratio:
                log.info(f"📋 RECHAZO [{symbol}] {setup_type} {direction}: "
                         f"ATR contrayendo (ratio={atr_ratio:.3f} < {self.cfg.atr_expansion_min_ratio})")
                return None
        
        # Pasó todos los filtros → SEÑAL VÁLIDA
        return {
            "symbol"    : symbol,
            "direction" : direction,
            "setup_type": setup["type"],
            "atr"       : atr,
            "rsi"       : float(rsi.iloc[-1]),
            "details"   : setup,
            "df"        : df,    # v1.1.15: para metadata journal
            "rsi_series": rsi,   # v1.1.15: para metadata journal
        }
    
    def _check_confirmation_candle(self, df: pd.DataFrame, direction: str) -> bool:
        """
        v1.1.3: La última vela cerrada DEBE confirmar la dirección del trade.
        BUY: vela alcista (close > open)
        SELL: vela bajista (close < open)
        Adicionalmente, las últimas 2 velas no deben mostrar momentum FUERTE en contra.
        """
        if len(df) < 3:
            return False
        
        last = df.iloc[-1]
        prev = df.iloc[-2]
        
        # Vela actual debe confirmar dirección
        if direction == "BUY":
            if last['close'] <= last['open']:
                return False  # vela bajista, no confirma BUY
            # Ni vela anterior debe ser bajista fuerte (>1.5x cuerpo)
            prev_body = abs(prev['close'] - prev['open'])
            last_body = abs(last['close'] - last['open'])
            if prev['close'] < prev['open'] and prev_body > last_body * 1.5:
                return False  # vela anterior bajista mucho mayor
            return True
        else:  # SELL
            if last['close'] >= last['open']:
                return False  # vela alcista, no confirma SELL
            prev_body = abs(prev['close'] - prev['open'])
            last_body = abs(last['close'] - last['open'])
            if prev['close'] > prev['open'] and prev_body > last_body * 1.5:
                return False
            return True
    
    def _check_confirmation_candle_lax(self, df: pd.DataFrame, direction: str) -> bool:
        """
        v1.1.12: Versión LAXA del filtro de confirmación, pensada para TURTLE_SOUP.
        
        TURTLE_SOUP ya es una vela de reversión (falso breakout), pero v1.1.11
        permitía abrir sin NINGÚN chequeo de momentum actual. Eso causó que
        operaciones se abrieran contra el flujo inmediato (4/4 pérdidas el primer día).
        
        Este filtro RECHAZA solo si:
        - La vela actual tiene momentum FUERTE en CONTRA de la dirección
          (cuerpo grande contrario, ej: BUY pero vela bajista con cuerpo > 70% del rango)
        - Y la vela anterior también es contraria fuerte
        
        ACEPTA:
        - Vela actual en la dirección (cualquier tamaño)
        - Doji (cuerpo pequeño respecto al rango)
        - Vela actual en contra pero indecisa (cuerpo pequeño)
        - Cualquier combinación que no sea "ambas velas fuerte en contra"
        """
        if len(df) < 3:
            return False
        
        last = df.iloc[-1]
        prev = df.iloc[-2]
        
        last_range = last['high'] - last['low']
        prev_range = prev['high'] - prev['low']
        if last_range <= 0 or prev_range <= 0:
            return True  # sin rango válido, no bloquear
        
        last_body = abs(last['close'] - last['open'])
        prev_body = abs(prev['close'] - prev['open'])
        last_body_pct = last_body / last_range
        prev_body_pct = prev_body / prev_range
        
        # Cuerpo "fuerte" = cuerpo > 60% del rango total
        STRONG_BODY_THRESHOLD = 0.60
        
        last_is_contrary_strong = False
        prev_is_contrary_strong = False
        
        if direction == "BUY":
            if last['close'] < last['open'] and last_body_pct > STRONG_BODY_THRESHOLD:
                last_is_contrary_strong = True
            if prev['close'] < prev['open'] and prev_body_pct > STRONG_BODY_THRESHOLD:
                prev_is_contrary_strong = True
        else:  # SELL
            if last['close'] > last['open'] and last_body_pct > STRONG_BODY_THRESHOLD:
                last_is_contrary_strong = True
            if prev['close'] > prev['open'] and prev_body_pct > STRONG_BODY_THRESHOLD:
                prev_is_contrary_strong = True
        
        # Rechaza solo si AMBAS velas son fuerte contrarias (momentum claro en contra)
        if last_is_contrary_strong and prev_is_contrary_strong:
            return False
        
        return True
    
    def _check_price_position(self, df: pd.DataFrame, direction: str, setup: dict,
                              atr: float = None) -> bool:
        """
        v1.1.3: Verifica que el precio actual NO esté ya en zona de pérdida
        respecto al setup detectado.
        v1.1.8: Verifica TAMBIÉN que el precio no esté demasiado lejos del swing
        en la dirección del trade (entradas tardías, "stale signals").
        
        Para SELL: precio actual debe estar BAJO el high del setup, y no
                   demasiado por DEBAJO (no entrar después de gran caída).
        Para BUY: precio actual debe estar SOBRE el low del setup, y no
                  demasiado por ENCIMA (no entrar después de gran rebote).
        """
        last = df.iloc[-1]
        current_close = last['close']
        
        setup_type = setup.get("type", "")
        
        # v1.1.8: Distancia máxima permitida desde el swing/extremo
        if atr is None:
            atr = self._calc_atr(df, self.cfg.atr_period)
        max_distance = atr * self.cfg.max_entry_distance_atr
        
        if setup_type == "TURTLE_SOUP":
            extreme = setup.get("extreme", 0)
            if extreme == 0:
                return True  # sin dato, permitir
            
            if direction == "BUY":
                # El precio NO debe estar por debajo del extremo del falso breakout
                if current_close < extreme:
                    return False
                # v1.1.8: NO debe estar demasiado por ENCIMA (rebote ya consumado)
                if current_close > extreme + max_distance:
                    return False
                return True
            else:  # SELL
                if current_close > extreme:
                    return False
                # v1.1.8: NO debe estar demasiado por DEBAJO
                if current_close < extreme - max_distance:
                    return False
                return True
        
        elif setup_type == "DIVERGENCE":
            price2 = setup.get("price2", 0)
            if price2 == 0:
                return True
            
            if direction == "BUY":
                # El precio NO debe estar muy por debajo del swing low
                if current_close < price2 * 0.999:
                    return False
                # v1.1.8: NO debe estar demasiado por ENCIMA del swing low
                # (entrar en la cima del rebote = caso bug NZDUSDm)
                if current_close > price2 + max_distance:
                    return False
                return True
            else:  # SELL
                if current_close > price2 * 1.001:
                    return False
                # v1.1.8: NO debe estar demasiado por DEBAJO del swing high
                if current_close < price2 - max_distance:
                    return False
                return True
        
        elif setup_type == "EXHAUSTION":
            extreme = setup.get("pin_extreme", 0)
            if extreme == 0:
                return True
            
            if direction == "BUY":
                if current_close < extreme:
                    return False
                # v1.1.8: tope superior
                if current_close > extreme + max_distance:
                    return False
                return True
            else:
                if current_close > extreme:
                    return False
                # v1.1.8: tope inferior
                if current_close < extreme - max_distance:
                    return False
                return True
        
        return True
    
    def _check_h4_alignment(self, symbol: str, direction: str) -> Optional[bool]:
        """
        v1.1.18 FIX: Verifica si H4 tiene tendencia definida.
        
        BUG v1.1.2 → v1.1.17: la función devolvía None para TODOS los setups
        de reversal (TURTLE_SOUP, DIVERGENCE) porque asumía que "H4 contra = 
        reversal = ok". Esto hacía que el filtro H4 NUNCA se activara para
        reversal setups (100% de las señales del bot).
        
        Nuevo criterio v1.1.18:
        - True  = H4 tiene tendencia definida (EMA10 > EMA30 para BUY, o < para SELL)
        - False = H4 va claramente contra la dirección del trade
        - None  = H4 sin datos suficientes (≤ 30 barras)
        
        La lógica correcta para reversals: queremos entrar BUY cuando H4 es
        bajista pero EMPIEZA a girar, o SELL cuando H4 es alcista pero gira.
        El filtro relevante es si hay momentum reciente a favor en H1, no en H4.
        
        Para esta estrategia: H4 en contra (ej: alcista) NO contraindica una
        SELL de reversal en extremo. Lo que contraindica es H4 muy fuerte en
        una dirección (momentum fuerte no reversado). Filtramos por si el precio
        de H4 está sobre / bajo la EMA para tener contexto de tendencia general.
        """
        try:
            rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_H4, 0, 50)
            if rates is None or len(rates) < 30:
                return None  # Sin datos: no bloquear
            
            df_h4 = pd.DataFrame(rates)
            ema10 = df_h4["close"].ewm(span=10, adjust=False).mean()
            ema30 = df_h4["close"].ewm(span=30, adjust=False).mean()
            last_close = df_h4["close"].iloc[-1]
            
            # Tendencia H4 actual
            h4_bull = ema10.iloc[-1] > ema30.iloc[-1]
            h4_bear = ema10.iloc[-1] < ema30.iloc[-1]
            
            # Pendiente EMA10 H4 (momentum de las últimas 3 barras)
            ema10_slope = ema10.iloc[-1] - ema10.iloc[-4] if len(ema10) >= 4 else 0
            
            if direction == "BUY":
                # BUY reversal funciona mejor cuando H4 empieza a girar alcista
                # (ema10_slope >= 0) o ya es bullish. Si H4 es fuertemente bajista
                # con slope negativo fuerte, baja probabilidad de reversal.
                if h4_bear and ema10_slope < 0:
                    return False  # H4 bajista Y acelerando a la baja → no es momento de BUY
                return True       # H4 neutral, alcista, o bajista pero girando
            
            else:  # SELL
                if h4_bull and ema10_slope > 0:
                    return False  # H4 alcista Y acelerando al alza → no es momento de SELL
                return True       # H4 neutral, bajista, o alcista pero girando
        
        except Exception:
            return None

    # ──────────────────────────────────────────────────
    #  CHECKS DE SEGURIDAD ANTES DE OPERAR
    # ──────────────────────────────────────────────────
    
    def _can_open_trade(self, direction: str, symbol: str = None) -> Tuple[bool, str]:
        """
        Verifica si es seguro abrir una operación.
        
        v1.1.1 - 5 NUEVOS CHECKS:
        1. Daily loss limit (existente)
        2. Max trades totales (existente)
        3. Max por dirección REDUCIDO a 2 (era 5)
        4. Anti-clustering ALARGADO a 30min (era 10)
        5. NEW: Cooldown por símbolo (240 min, evita re-entries rápidas)
        6. NEW: Max trades correlacionados USD (evita 8 trades USD-side)
        7. NEW: Pausa por DD intraday (>5% en 1hr → pause 60min)
        """
        info = mt5.account_info()
        if info is None:
            return False, "No account info"
        
        # Check 1: Daily loss limit
        if self._initial_balance > 0:
            loss_pct = ((self._initial_balance - info.equity) / self._initial_balance) * 100
            if loss_pct >= self.cfg.daily_loss_limit:
                return False, f"Daily loss limit {loss_pct:.1f}% > {self.cfg.daily_loss_limit}%"
        
        # Check 2: NEW v1.1.1 - Pausa por DD intraday brusco
        if hasattr(self, '_dd_pause_until') and self._dd_pause_until > time.time():
            remaining = (self._dd_pause_until - time.time()) / 60
            return False, f"DD pause activa: {remaining:.0f} min restantes"
        
        # Check intraday DD - si bajó >X% en menos de 1 hora
        if self._initial_balance > 0:
            dd_pct = ((self._initial_balance - info.equity) / self._initial_balance) * 100
            if dd_pct >= self.cfg.intraday_dd_pause_pct:
                self._dd_pause_until = time.time() + (self.cfg.intraday_dd_pause_minutes * 60)
                log.warning(f"⚠️  Intraday DD {dd_pct:.1f}% > {self.cfg.intraday_dd_pause_pct}% — "
                            f"PAUSA {self.cfg.intraday_dd_pause_minutes}min activada")
                return False, f"Intraday DD pause activado por DD {dd_pct:.1f}%"
        
        # Posiciones del bot
        pos = mt5.positions_get()
        pos_bot = [p for p in pos if p.magic == self.cfg.magic] if pos else []
        
        # Check 3: Max trades totales
        if len(pos_bot) >= self.cfg.max_trades:
            return False, f"Max trades alcanzado ({len(pos_bot)}/{self.cfg.max_trades})"
        
        # Check 4: Max por dirección (REDUCIDO v1.1.1: 5→2)
        target_type = 0 if direction == "BUY" else 1
        same_dir = sum(1 for p in pos_bot if p.type == target_type)
        if same_dir >= self.cfg.max_per_direction:
            return False, f"Max {direction} alcanzado ({same_dir}/{self.cfg.max_per_direction})"
        
        # Check 5: Anti-clustering general (ALARGADO v1.1.1: 10→30 min)
        if pos_bot:
            most_recent_open_time = max(p.time for p in pos_bot)
            now = int(time.time())
            minutes_since_last = (now - most_recent_open_time) / 60
            
            # v1.1.21: cooldown dinámico por sesión activa
            cooldown = self._get_dynamic_cooldown_minutes()
            if minutes_since_last < cooldown:
                return False, f"Anti-clustering: {minutes_since_last:.0f}min < {cooldown}min (sesión)"
        
        # Check 6: NEW v1.1.1 - Cooldown por símbolo específico
        if symbol and hasattr(self, '_last_trade_per_symbol'):
            last_time = self._last_trade_per_symbol.get(symbol, 0)
            if last_time > 0:
                minutes_since = (time.time() - last_time) / 60
                if minutes_since < self.cfg.min_minutes_same_symbol:
                    return False, (f"Cooldown símbolo [{symbol}]: {minutes_since:.0f}min "
                                  f"< {self.cfg.min_minutes_same_symbol}min")
        
        # Check 7: NEW v1.1.1 - Correlación USD
        # Detectar si esta nueva operación añadiría más exposición a USD-side
        if symbol:
            usd_correlated_count = self._count_usd_correlated(pos_bot, symbol, direction)
            if usd_correlated_count >= self.cfg.max_usd_correlated:
                return False, (f"Max USD correlated: {usd_correlated_count}/{self.cfg.max_usd_correlated} "
                              f"(diversificá moneda base)")
        
        return True, "OK"
    
    def _count_usd_correlated(self, pos_bot: list, new_symbol: str, new_direction: str) -> int:
        """
        Cuenta posiciones existentes que apuestan a la misma dirección de USD.
        
        Ejemplo:
        - EURUSD BUY → USD débil
        - GBPUSD BUY → USD débil
        - USDCAD SELL → USD débil
        - USDJPY SELL → USD débil
        
        Si ya hay 3 trades USD-débil y nuevo trade también es USD-débil → bloqueo.
        
        Returns: número de posiciones correlacionadas (incluyendo la nueva propuesta)
        """
        # Determinar dirección USD del nuevo trade
        new_usd_direction = self._usd_direction(new_symbol, new_direction)
        if new_usd_direction is None:
            # No es par USD, no aplica correlación
            return 0
        
        # Contar trades existentes con misma dirección USD
        count = 1  # incluye la nueva
        for p in pos_bot:
            existing_dir = "BUY" if p.type == 0 else "SELL"
            existing_usd_dir = self._usd_direction(p.symbol, existing_dir)
            if existing_usd_dir == new_usd_direction:
                count += 1
        
        return count
    
    def _usd_direction(self, symbol: str, direction: str) -> str:
        """
        Determina la "dirección USD" de un trade.
        
        Returns:
            "USD_STRONG" si el trade apuesta a USD fuerte
            "USD_WEAK" si el trade apuesta a USD débil
            None si el par no involucra USD directamente
        """
        sym = symbol.replace("m", "").upper()  # quitar sufijo broker
        
        if sym.startswith("USD"):
            # USDXXX: BUY=USD fuerte, SELL=USD débil
            return "USD_STRONG" if direction == "BUY" else "USD_WEAK"
        elif sym.endswith("USD"):
            # XXXUSD: BUY=USD débil (compras XXX vs USD), SELL=USD fuerte
            return "USD_WEAK" if direction == "BUY" else "USD_STRONG"
        else:
            # No tiene USD directo (EURJPY, AUDCAD, XAUEUR, etc.)
            return None

    def _can_open_symbol(self, symbol: str) -> bool:
        """Verifica si ya hay posición en este símbolo."""
        pos = mt5.positions_get(symbol=symbol)
        if pos:
            return not any(p.magic == self.cfg.magic for p in pos)
        return True

    # ──────────────────────────────────────────────────
    #  FILTRO DE HORARIO
    # ──────────────────────────────────────────────────
    
    def _is_trading_hours(self) -> bool:
        """
        Verifica si estamos en horario operativo.
        FIX v1.0.5: Usa timezone-aware UTC para evitar bugs con utcnow() en Win.
        """
        from datetime import timezone
        now = datetime.now(timezone.utc)
        hour = now.hour
        weekday = now.weekday()  # 0=Mon, 6=Sun
        
        # No operar fin de semana (sábado y domingo)
        if weekday >= 5:
            return False
        
        # Domingo no opera (forex abre lunes 00:00 UTC)
        # Viernes después de cierre semanal
        if weekday == 4 and hour >= self.cfg.skip_friday_after:
            return False
        
        # Horario operativo
        if not (self.cfg.operate_start_hour <= hour <= self.cfg.operate_end_hour):
            return False
        
        return True

    # ──────────────────────────────────────────────────
    #  COLOCACIÓN DE ORDEN
    # ──────────────────────────────────────────────────
    
    def _place_order(self, sig: Dict):
        """Coloca orden con SL/TP y guarda metadata para TP escalonado."""
        symbol    = sig["symbol"]
        direction = sig["direction"]
        atr       = sig["atr"]
        
        tick = mt5.symbol_info_tick(symbol)
        sym  = mt5.symbol_info(symbol)
        if not tick or not sym:
            log.warning(f"[{symbol}] No tick info — skip")
            return
        
        info = mt5.account_info()
        if not info:
            return
        
        # Calcular SL basado en el extremo del setup
        details = sig["details"]
        setup_type = sig["setup_type"]
        
        point = sym.point
        
        if direction == "BUY":
            entry = tick.ask
            
            # SL: extremo del setup + buffer
            if setup_type == "DIVERGENCE":
                extreme = details["price2"]  # low del segundo swing
            elif setup_type == "TURTLE_SOUP":
                extreme = details["extreme"]  # low del falso breakout
            else:  # EXHAUSTION
                extreme = details["pin_extreme"]
            
            sl = min(extreme, entry) - (atr * self.cfg.sl_atr_mult)
            risk_distance = entry - sl
            # v1.1.21: TP2 multiplier dinámico según ATR expansion
            tp2_mult = self._get_dynamic_tp_multiplier(sig)
            tp1 = entry + (risk_distance * self.cfg.tp1_r_multiple)
            tp2 = entry + (risk_distance * tp2_mult)
            order_type = mt5.ORDER_TYPE_BUY
            
        else:  # SELL
            entry = tick.bid
            
            if setup_type == "DIVERGENCE":
                extreme = details["price2"]  # high del segundo swing
            elif setup_type == "TURTLE_SOUP":
                extreme = details["extreme"]
            else:
                extreme = details["pin_extreme"]
            
            sl = max(extreme, entry) + (atr * self.cfg.sl_atr_mult)
            risk_distance = sl - entry
            # v1.1.21: TP2 multiplier dinámico según ATR expansion
            tp2_mult = self._get_dynamic_tp_multiplier(sig)
            tp1 = entry - (risk_distance * self.cfg.tp1_r_multiple)
            tp2 = entry - (risk_distance * tp2_mult)
            order_type = mt5.ORDER_TYPE_SELL
        
        # Calcular volumen según risk%
        # v1.1.2: Usar risk ADAPTATIVO (cambia según rachas)
        risk_amount = info.balance * (self._current_risk_pct / 100)
        
        # v1.1.16 FIX: Tick value para CÁLCULO DE RIESGO debe ser tick_value_loss
        # (no trade_tick_value que es alias de _profit). Pueden diferir para
        # contratos con currency_profit ≠ moneda de la cuenta (ej: JP225m cotizado
        # en JPY sobre cuenta USD). El bug v1.1.15 abrió ~2× los lotes en JP225m.
        tick_value_loss   = getattr(sym, "trade_tick_value_loss", 0)
        tick_value_profit = getattr(sym, "trade_tick_value_profit", 0)
        tick_value_default = sym.trade_tick_value  # alias de _profit, mantenido por compatibilidad
        
        # Si _loss está disponible y > 0, usarlo (más conservador para sizing)
        if tick_value_loss > 0:
            tick_value = tick_value_loss
            tv_source = "loss"
        elif tick_value_profit > 0:
            tick_value = tick_value_profit
            tv_source = "profit"
        else:
            tick_value = tick_value_default
            tv_source = "default"
        
        tick_size = sym.trade_tick_size
        if tick_size == 0:
            tick_size = point
        
        risk_per_unit = abs(risk_distance / tick_size) * tick_value
        if risk_per_unit == 0:
            log.warning(f"[{symbol}] risk_per_unit=0 — skip")
            return
        
        volume = risk_amount / risk_per_unit
        
        # v1.1.16: Logging detallado del cálculo (para auditoría)
        log.debug(f"[{symbol}] CÁLCULO LOTE: balance=${info.balance:.2f} "
                  f"risk={self._current_risk_pct}% (=${risk_amount:.2f}) | "
                  f"risk_dist={risk_distance:.5f} | tick_size={tick_size} "
                  f"tick_value={tick_value} (src:{tv_source}) | "
                  f"loss={tick_value_loss} profit={tick_value_profit} | "
                  f"risk/unit=${risk_per_unit:.4f} → vol_raw={volume:.4f}")
        
        # Ajustar al step del símbolo
        vol_step = sym.volume_step
        volume = round(volume / vol_step) * vol_step
        volume = max(sym.volume_min, min(volume, sym.volume_max))
        
        if volume < sym.volume_min:
            log.warning(f"[{symbol}] Volumen calculado {volume} < min {sym.volume_min} — skip")
            return
        
        # v1.1.16: VALIDACIÓN DE SANIDAD — abortar si el riesgo real estimado
        # supera 2× el risk_amount intentado (proteger de bugs futuros tipo JP225m).
        estimated_risk = volume * abs(risk_distance / tick_size) * tick_value
        if estimated_risk > risk_amount * 2.0:
            log.warning(f"❌ [{symbol}] ABORT: riesgo estimado ${estimated_risk:.2f} > 2× target ${risk_amount:.2f} "
                        f"— posible tick_value mal calculado")
            return
        elif estimated_risk > risk_amount * 1.5:
            log.warning(f"⚠️  [{symbol}] Riesgo estimado ${estimated_risk:.2f} > 1.5× target ${risk_amount:.2f} "
                        f"(vol={volume}, tick_value={tick_value} src:{tv_source})")
        
        # ════════════════════════════════════════════════════════════
        # VALIDACIONES CRÍTICAS PRE-ORDEN (especialmente para REAL)
        # ════════════════════════════════════════════════════════════
        
        # 1. Verificar que el spread no esté loco (típico en noticias)
        spread_pts = (tick.ask - tick.bid) / point if point > 0 else 0
        max_spread_normal = 50  # 50 puntos = spread normal
        if self.cfg.MODE == "REAL":
            max_spread_normal = 30  # Más estricto en real
        
        if spread_pts > max_spread_normal:
            log.warning(f"❌ [{symbol}] Spread anormal: {spread_pts:.0f}pts (max: {max_spread_normal}) — skip")
            return
        
        # 1b. v1.1.3: Spread + buffer no consume el SL
        sl_distance_pts = abs(entry - sl) / point if point > 0 else 0
        if sl_distance_pts > 0:
            # v1.1.3: agregar buffer de 5pts al cálculo (cubre slippage)
            effective_spread = spread_pts + 5
            spread_to_sl_ratio = effective_spread / sl_distance_pts
            if spread_to_sl_ratio > self.cfg.max_spread_to_sl_pct:
                log.warning(f"❌ [{symbol}] Spread+buffer/SL: {spread_to_sl_ratio:.1%} > "
                            f"{self.cfg.max_spread_to_sl_pct:.0%} — skip (v1.1.3)")
                return
        
        # 1c. NEW v1.1.3: El precio actual NO debe estar ya cerca del SL
        # (entrar ya en pérdida es la peor situación)
        if direction == "BUY":
            distance_to_sl = (entry - sl) / point  # cuánto sube/baja para SL
            current_loss_pts = (entry - tick.ask) / point if tick.ask < entry else 0
        else:
            distance_to_sl = (sl - entry) / point
            current_loss_pts = (tick.bid - entry) / point if tick.bid > entry else 0
        
        # Si entrar ya implica estar 25%+ del camino al SL → skip
        if distance_to_sl > 0 and current_loss_pts / distance_to_sl > 0.25:
            log.warning(f"❌ [{symbol}] Entrada en pérdida ({current_loss_pts:.0f}pts ya hacia SL) — skip (v1.1.3)")
            return
        
        # 2. Verificar que SL/TP estén lo suficientemente lejos (stops level)
        stops_level = sym.trade_stops_level
        if stops_level > 0:
            min_dist = stops_level * point
            sl_dist = abs(entry - sl)
            tp_dist = abs(entry - tp2)
            if sl_dist < min_dist or tp_dist < min_dist:
                log.warning(f"❌ [{symbol}] SL/TP muy cerca (min: {stops_level}pts) — skip")
                return
        
        # 3. Verificar margen disponible
        if info.margin_free < risk_amount * 3:  # Min 3x el risk para margen
            log.warning(f"❌ [{symbol}] Margen libre insuficiente: ${info.margin_free:.2f} — skip")
            return
        
        # 4. Validar que el volumen final sea razonable
        if volume > info.balance / 100:  # Volumen > 1% del balance es sospechoso
            log.warning(f"⚠️  [{symbol}] Volumen alto: {volume} para balance ${info.balance:.2f}")
        
        # ════════════════════════════════════════════════════════════
        
        # Enviar orden
        request = {
            "action"      : mt5.TRADE_ACTION_DEAL,
            "symbol"      : symbol,
            "volume"      : volume,
            "type"        : order_type,
            "price"       : entry,
            "sl"          : sl,
            "tp"          : tp2,  # TP final (TP1 se maneja con cierre parcial)
            "deviation"   : self.cfg.max_slippage_pts,  # FIX: usa config según MODE
            "magic"       : self.cfg.magic,
            "comment"     : f"DH_{setup_type[:4]}",
            "type_time"   : mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_IOC,
        }
        
        result = mt5.order_send(request)
        
        if result and result.retcode == mt5.TRADE_RETCODE_DONE:
            # Verificar slippage real vs esperado (importante en REAL)
            actual_price = result.price
            slippage_pts = abs(actual_price - entry) / point if point > 0 else 0
            slippage_warn = ""
            if slippage_pts > 5:
                slippage_warn = f" ⚠️ slippage:{slippage_pts:.1f}pts"
            
            log.info(f"✅ [{symbol}] ABIERTA {direction} | Setup: {setup_type} | "
                     f"Vol: {volume:.2f} | Entry: {actual_price:.5f} | SL: {sl:.5f} | TP: {tp2:.5f} | "
                     f"Risk: ${risk_amount:.2f}{slippage_warn}")
            # Marcar TP1 como no alcanzado para esta posición
            self._tp1_hit[result.order] = False
            
            # v1.1.15: Capturar metadata del contexto al abrir
            try:
                df_open = sig.get("df")
                rsi_open = sig.get("rsi_series")
                if df_open is not None and rsi_open is not None:
                    self._capture_open_metadata(
                        ticket=result.order, symbol=symbol, direction=direction,
                        setup_type=setup_type, entry=actual_price, sl=sl, tp=tp2,
                        volume=volume, risk_usd=risk_amount,
                        df=df_open, rsi=rsi_open, atr=atr, setup=details
                    )
            except Exception as e:
                log.warning(f"⚠️  Error en _capture_open_metadata: {e}")
        else:
            err = result.comment if result else "no result"
            retcode = result.retcode if result else "?"
            log.warning(f"❌ [{symbol}] FALLA orden: {err} (retcode={retcode})")

    # ──────────────────────────────────────────────────
    #  GESTIÓN DE TP1 / BREAKEVEN / TRAILING
    # ──────────────────────────────────────────────────
    
    def _track_closed_trades(self):
        """
        v1.1.2: Detecta operaciones cerradas y actualiza racha + risk adaptativo.
        Lee history_deals_get para detectar cierres recientes del bot.
        """
        if not self.cfg.adaptive_risk_enabled:
            return
        
        # Buscar deals cerrados en últimos 5 minutos
        from_time = int(time.time()) - 300
        to_time = int(time.time())
        
        try:
            deals = mt5.history_deals_get(from_time, to_time)
            if deals is None:
                return
            
            for deal in deals:
                # Solo deals de cierre del bot que no hayamos visto
                if (deal.magic == self.cfg.magic and 
                    deal.entry == mt5.DEAL_ENTRY_OUT and  # cierre, no apertura
                    deal.ticket not in self._closed_tickets_seen):
                    
                    self._closed_tickets_seen.add(deal.ticket)
                    
                    # Profit neto del cierre
                    net_profit = deal.profit + deal.swap + deal.commission
                    
                    # v1.1.15: Determinar causa de cierre (heurística aproximada)
                    close_reason = "UNKNOWN"
                    try:
                        if hasattr(deal, "comment") and deal.comment:
                            cmt = deal.comment.lower()
                            if "tp" in cmt:
                                close_reason = "TP_HIT"
                            elif "sl" in cmt:
                                close_reason = "SL_HIT"
                            elif "tester" in cmt or "manual" in cmt:
                                close_reason = "MANUAL"
                        if close_reason == "UNKNOWN":
                            # Si no hay comment claro, inferir por profit
                            if net_profit > 0:
                                close_reason = "TP_OR_LOCK"
                            else:
                                close_reason = "SL_OR_MAE"
                    except Exception:
                        pass
                    
                    # v1.1.15: registrar en el journal
                    try:
                        # Buscar position_id correspondiente al ticket de cierre
                        # En MT5, el ticket del deal de cierre puede ser distinto del de apertura
                        position_id = getattr(deal, "position_id", deal.ticket)
                        # Probar con position_id y luego con ticket
                        for tk in [position_id, deal.ticket]:
                            if tk in self._trade_metadata:
                                self._record_close(
                                    ticket=tk,
                                    close_price=deal.price,
                                    pnl_usd=net_profit,
                                    close_reason=close_reason,
                                )
                                break
                    except Exception as e:
                        log.warning(f"⚠️  Error en _record_close: {e}")
                    
                    if net_profit > 0:
                        self._consecutive_wins += 1
                        self._consecutive_losses = 0
                        log.debug(f"📊 Win #{self._consecutive_wins} consecutivo (+${net_profit:.2f})")
                    elif net_profit < 0:
                        self._consecutive_losses += 1
                        self._consecutive_wins = 0
                        log.debug(f"📊 Loss #{self._consecutive_losses} consecutivo (${net_profit:.2f})")
                    
                    # Aplicar risk adaptativo
                    self._update_adaptive_risk()
        except Exception as e:
            log.debug(f"Error tracking closed trades: {e}")
    
    def _update_adaptive_risk(self):
        """v1.1.2: Ajusta risk_pct según racha actual."""
        old_risk = self._current_risk_pct
        
        if self._consecutive_losses >= self.cfg.losses_for_risk_reduction:
            # Bajar a 50%
            new_risk = self.cfg.risk_pct_base * self.cfg.risk_reduction_factor
            if abs(new_risk - self._current_risk_pct) > 0.01:
                self._current_risk_pct = new_risk
                log.warning(f"⚠️  RISK REDUCIDO: {old_risk:.2f}% → {new_risk:.2f}% "
                            f"({self._consecutive_losses} losses seguidas)")
        elif self._consecutive_wins >= self.cfg.wins_for_risk_restore:
            # Restaurar base
            if abs(self.cfg.risk_pct_base - self._current_risk_pct) > 0.01:
                self._current_risk_pct = self.cfg.risk_pct_base
                log.info(f"✅ RISK RESTAURADO: {old_risk:.2f}% → {self._current_risk_pct:.2f}% "
                         f"({self._consecutive_wins} wins seguidas)")
    
    def _smart_exit_check(self, position, current_r: float, sym) -> bool:
        """
        v1.1.2: Verifica si la operación debe cerrarse por:
        - Time Stop escalonado
        - MAE Filter (peor pérdida > 70% del SL)
        
        Returns True si CERRÓ la operación, False si sigue abierta.
        """
        if not self.cfg.time_stop_enabled:
            return False
        
        # Tiempo desde apertura (minutos)
        age_minutes = (time.time() - position.time) / 60
        
        # Período de gracia: no tocar
        if age_minutes < self.cfg.grace_period_minutes:
            return False
        
        # ── MAE Filter: pérdida llegó al X% del SL → cierre ──
        mae = self._position_max_adverse.get(position.ticket, 0)
        if mae <= -self.cfg.mae_threshold_pct:
            self._close_position(position, f"MAE filter ({mae:.2%} del SL)")
            return True
        
        # ── Time Stop T+1h: si no llegó a +0.3R, mover SL más cerca ──
        if 60 <= age_minutes < 120:
            if current_r < 0.3:
                # Mover SL al 70% del riesgo (en lugar del 100%)
                point = sym.point
                entry = position.price_open
                initial_risk_pts = abs(entry - position.sl)
                new_risk_pts = initial_risk_pts * self.cfg.time_stop_1h_sl_pct
                
                if position.type == 0:  # BUY
                    new_sl = entry - new_risk_pts
                    sl_better = new_sl > position.sl
                else:  # SELL
                    new_sl = entry + new_risk_pts
                    sl_better = new_sl < position.sl
                
                if sl_better:
                    self._modify_sl(position, new_sl, 
                                    f"⏰ Time Stop 1h: SL al {self.cfg.time_stop_1h_sl_pct:.0%}")
        
        # ── Time Stop T+2h: si no llegó a +0.5R, cierre forzado ──
        if age_minutes >= 120 and self.cfg.time_stop_2h_force_close:
            if current_r < 0.5:
                self._close_position(position, 
                                     f"⏰ Time Stop 2h: {current_r:.2f}R < 0.5R")
                return True
        
        return False
    
    def _close_position(self, position, reason: str):
        """v1.1.2: Cierra una posición completa con logging."""
        tick = mt5.symbol_info_tick(position.symbol)
        if not tick:
            return
        
        close_type = mt5.ORDER_TYPE_SELL if position.type == 0 else mt5.ORDER_TYPE_BUY
        close_request = {
            "action"   : mt5.TRADE_ACTION_DEAL,
            "symbol"   : position.symbol,
            "volume"   : position.volume,
            "type"     : close_type,
            "position" : position.ticket,
            "price"    : tick.bid if position.type == 0 else tick.ask,
            "deviation": 20,
            "magic"    : self.cfg.magic,
            "comment"  : "smart_exit",
        }
        result = mt5.order_send(close_request)
        if result and result.retcode == mt5.TRADE_RETCODE_DONE:
            log.info(f"🚪 [{position.symbol}] CIERRE FORZADO ({reason}) | "
                     f"P&L: ${position.profit:.2f}")
            # v1.1.22: marcar motivo para el journal
            self._close_reasons[position.ticket] = reason
    
    def _manage_positions(self):
        """
        v1.1.2 — Smart Exit + Profit Locker.
        
        Smart Exit (NEW v1.1.2):
        - Time stop escalonado (gracia 30min, T+1h reduce SL, T+2h cierre)
        - MAE filter (cierre si pérdida > 70% del SL)
        - Tracking de wins/losses para risk adaptativo
        
        Profit Locker (mantiene v1.1.0):
        - BE temprano 0.5R, TP1 parcial 1R
        - Locks progresivos, TP extender, trailing
        """
        # ═══════════════════════════════════════════════════
        # v1.1.2: Detectar cierres → actualizar risk adaptativo
        # ═══════════════════════════════════════════════════
        self._track_closed_trades()
        
        pos = mt5.positions_get()
        if not pos:
            return
        
        pos_bot = [p for p in pos if p.magic == self.cfg.magic]
        
        for p in pos_bot:
            tick = mt5.symbol_info_tick(p.symbol)
            sym  = mt5.symbol_info(p.symbol)
            if not tick or not sym:
                continue
            
            current_price = tick.bid if p.type == 0 else tick.ask
            entry = p.price_open
            point = sym.point
            
            # Calcular R actual
            if p.type == 0:  # BUY
                initial_risk = entry - p.sl if p.sl > 0 else 0
                current_profit_pts = current_price - entry
            else:  # SELL
                initial_risk = p.sl - entry if p.sl > 0 else 0
                current_profit_pts = entry - current_price
            
            if initial_risk <= 0:
                continue
            
            # v1.1.2: Track MAE (peor pérdida) y MFE (mejor ganancia)
            current_r = current_profit_pts / initial_risk
            self._position_max_adverse[p.ticket] = min(
                self._position_max_adverse.get(p.ticket, 0), current_r
            )
            self._position_max_favorable[p.ticket] = max(
                self._position_max_favorable.get(p.ticket, 0), current_r
            )
            
            # ═══════════════════════════════════════════════
            # SMART EXIT v1.1.2 — Verificar ANTES del profit locker
            # ═══════════════════════════════════════════════
            if self._smart_exit_check(p, current_r, sym):
                continue  # Ya se cerró, saltar al siguiente
            
            # Alias para compatibilidad con código de Profit Locker
            r_multiple = current_r
            
            r_multiple = current_profit_pts / initial_risk
            
            # ════════════════════════════════════════════════
            # NIVEL 1: BREAKEVEN TEMPRANO (a 0.5R)
            # ════════════════════════════════════════════════
            if r_multiple >= self.cfg.breakeven_r_trigger:
                buffer = point * self.cfg.breakeven_buffer_pts
                
                if p.type == 0:  # BUY
                    new_sl = entry + buffer
                    sl_better = new_sl > p.sl
                else:  # SELL
                    new_sl = entry - buffer
                    sl_better = new_sl < p.sl or p.sl == 0
                
                if sl_better:
                    self._modify_sl(p, new_sl, f"🔒 BE temprano @ {r_multiple:.2f}R")
            
            # ════════════════════════════════════════════════
            # NIVEL 2: TP1 PARCIAL (a 1.0R) - cierra 50% del lote
            # ════════════════════════════════════════════════
            if not self._tp1_hit.get(p.ticket, False):
                if r_multiple >= self.cfg.tp1_r_multiple:
                    close_volume = round(p.volume * self.cfg.tp1_close_pct / sym.volume_step) * sym.volume_step
                    close_volume = max(sym.volume_min, close_volume)
                    
                    if close_volume < p.volume:
                        close_type = mt5.ORDER_TYPE_SELL if p.type == 0 else mt5.ORDER_TYPE_BUY
                        close_request = {
                            "action"   : mt5.TRADE_ACTION_DEAL,
                            "symbol"   : p.symbol,
                            "volume"   : close_volume,
                            "type"     : close_type,
                            "position" : p.ticket,
                            "price"    : tick.bid if p.type == 0 else tick.ask,
                            "deviation": 20,
                            "magic"    : self.cfg.magic,
                            "comment"  : "TP1_parcial",
                        }
                        result = mt5.order_send(close_request)
                        if result and result.retcode == mt5.TRADE_RETCODE_DONE:
                            log.info(f"🎯 [{p.symbol}] TP1 HIT — cerrado {close_volume:.2f} "
                                     f"@ {r_multiple:.2f}R ✅")
                            self._tp1_hit[p.ticket] = True
            
            # ════════════════════════════════════════════════
            # NIVEL 3: PROFIT LOCK PROGRESIVO (NUEVO v1.1.0)
            # Cada nivel R alcanzado → asegura un R determinado en el SL
            # ════════════════════════════════════════════════
            for r_trigger, r_to_lock in self.cfg.profit_lock_levels:
                if r_multiple >= r_trigger:
                    # Calcular el SL que asegura "r_to_lock" R de profit
                    lock_distance = initial_risk * r_to_lock
                    
                    if p.type == 0:  # BUY
                        new_sl = entry + lock_distance
                        sl_better = new_sl > p.sl
                    else:  # SELL
                        new_sl = entry - lock_distance
                        sl_better = new_sl < p.sl
                    
                    if sl_better:
                        self._modify_sl(p, new_sl, 
                                       f"💰 LOCK +{r_to_lock:.1f}R (alcanzó {r_multiple:.2f}R)")
                        break  # Solo aplicar el nivel más alto alcanzado
            
            # ════════════════════════════════════════════════
            # NIVEL 2b: DYNAMIC PROFIT LOCK (NUEVO v1.1.7)
            # Trackea el peak R flotante alcanzado y asegura un % del pico.
            # Convive con profit_lock_levels — solo mueve SL si es más favorable.
            # ════════════════════════════════════════════════
            if self.cfg.dynamic_lock_enabled:
                # Actualizar peak favorable en R-multiple
                peak_r_prev = self._position_max_favorable.get(p.ticket, 0.0)
                peak_r = max(peak_r_prev, r_multiple)
                if peak_r > peak_r_prev:
                    self._position_max_favorable[p.ticket] = peak_r
                
                # Solo activar si peak supera el umbral mínimo
                if peak_r >= self.cfg.dynamic_lock_min_r:
                    # Encontrar la fracción a asegurar según peak alcanzado
                    fraction_to_lock = 0.0
                    for peak_threshold, frac in self.cfg.dynamic_lock_table:
                        if peak_r >= peak_threshold:
                            fraction_to_lock = frac
                    
                    if fraction_to_lock > 0:
                        # R a asegurar = peak * fracción
                        r_to_lock_dyn = peak_r * fraction_to_lock
                        lock_distance_dyn = initial_risk * r_to_lock_dyn
                        
                        if p.type == 0:  # BUY
                            new_sl_dyn = entry + lock_distance_dyn
                            sl_better_dyn = new_sl_dyn > p.sl
                        else:  # SELL
                            new_sl_dyn = entry - lock_distance_dyn
                            sl_better_dyn = new_sl_dyn < p.sl
                        
                        if sl_better_dyn:
                            self._modify_sl(p, new_sl_dyn,
                                           f"🔐 DYN LOCK {fraction_to_lock*100:.0f}% del peak "
                                           f"{peak_r:.2f}R → asegura +{r_to_lock_dyn:.2f}R")
            
            # ════════════════════════════════════════════════
            # NIVEL 2c: SMART PROFIT LOCK (NUEVO v1.1.22)
            # Cierre al MERCADO si retroceso desde peak supera umbral % escalonado.
            # Antes de cerrar, consulta contexto de últimas 5 velas M1:
            # si el mercado sigue empujando a favor, espera 5 min.
            # ════════════════════════════════════════════════
            if self.cfg.smart_lock_enabled:
                peak_r_now = self._position_max_favorable.get(p.ticket, 0.0)
                # Calcular drawdown actual desde peak (en R)
                drawdown_r = peak_r_now - r_multiple
                drawdown_pct = (drawdown_r / peak_r_now) if peak_r_now > 0 else 0
                
                # Determinar umbral de drawdown según peak alcanzado
                close_threshold_pct = 0.0
                if peak_r_now >= 3.0:
                    close_threshold_pct = 0.15  # peak ≥3R: cierre si baja 15%
                elif peak_r_now >= 2.0:
                    close_threshold_pct = 0.20
                elif peak_r_now >= 1.0:
                    close_threshold_pct = 0.25
                elif peak_r_now >= 0.5:
                    close_threshold_pct = 0.30
                elif peak_r_now >= 0.3:
                    close_threshold_pct = 0.40
                
                # Si cumple criterio de cierre potencial
                if close_threshold_pct > 0 and drawdown_pct >= close_threshold_pct:
                    # Drawdown severo (≥45%) → cerrar siempre
                    if drawdown_pct >= 0.45:
                        self._close_position_at_market(
                            p,
                            reason=f"🎯 SMART LOCK SEVERO drawdown {drawdown_pct*100:.0f}% "
                                   f"desde peak {peak_r_now:.2f}R"
                        )
                        continue
                    
                    # Drawdown moderado → consultar contexto
                    grace_until = self._smart_lock_grace.get(p.ticket, 0)
                    now_ts = int(time.time())
                    
                    if grace_until > 0 and now_ts < grace_until:
                        # Estamos en período de gracia, esperar
                        pass
                    elif grace_until > 0 and now_ts >= grace_until:
                        # Gracia expiró sin recuperación → cerrar
                        if r_multiple < peak_r_now * (1 - close_threshold_pct):
                            self._close_position_at_market(
                                p,
                                reason=f"🎯 SMART LOCK gracia expirada drawdown "
                                       f"{drawdown_pct*100:.0f}% peak {peak_r_now:.2f}R"
                            )
                            continue
                        else:
                            # Recuperó durante la gracia, resetear
                            self._smart_lock_grace.pop(p.ticket, None)
                    else:
                        # Primera detección de drawdown moderado → analizar contexto
                        ctx_score = self._analyze_continuation_context(p)
                        
                        if ctx_score >= 3:
                            # Contexto fuerte a favor → 5 min de gracia
                            self._smart_lock_grace[p.ticket] = now_ts + 300
                            log.info(f"🎯 [{p.symbol}] SMART LOCK drawdown {drawdown_pct*100:.0f}% "
                                     f"pero contexto favorable (score {ctx_score}/4) — "
                                     f"gracia 5 min")
                        else:
                            # Contexto débil → cerrar
                            self._close_position_at_market(
                                p,
                                reason=f"🎯 SMART LOCK drawdown {drawdown_pct*100:.0f}% "
                                       f"peak {peak_r_now:.2f}R ctx:{ctx_score}/4"
                            )
                            continue
            
            # ════════════════════════════════════════════════
            # NIVEL 4: TP EXTENDER (¡NUEVO v1.1.0!)
            # Si el precio se acerca al TP Y el momentum sigue → extender
            # ════════════════════════════════════════════════
            if self.cfg.tp_extend_enabled and p.tp > 0:
                # Calcular % de progreso hacia TP
                if p.type == 0:  # BUY
                    tp_total_distance = p.tp - entry
                    current_progress = current_price - entry
                else:  # SELL
                    tp_total_distance = entry - p.tp
                    current_progress = entry - current_price
                
                progress_pct = (current_progress / tp_total_distance) if tp_total_distance > 0 else 0
                
                # Llegó al X% del TP
                if progress_pct >= self.cfg.tp_extend_trigger_pct:
                    # Verificar contador de extensiones
                    extensions = self._tp_extensions.get(p.ticket, 0)
                    
                    if extensions < self.cfg.tp_extend_max_count:
                        # Verificar momentum (RSI)
                        df = self._get_df(p.symbol, n=50)
                        if df is not None:
                            rsi = self._calc_rsi(df, self.cfg.rsi_period)
                            rsi_now = float(rsi.iloc[-1])
                            
                            # Para SELL: RSI debe seguir <50 (todavía bajista)
                            # Para BUY: RSI debe seguir >50 (todavía alcista)
                            momentum_ok = False
                            if p.type == 1 and rsi_now < self.cfg.tp_extend_rsi_threshold:
                                momentum_ok = True  # SELL con RSI<50 = momentum bajista sigue
                            elif p.type == 0 and rsi_now > self.cfg.tp_extend_rsi_threshold:
                                momentum_ok = True  # BUY con RSI>50 = momentum alcista sigue
                            
                            if momentum_ok:
                                # Extender TP
                                extend_distance = initial_risk * self.cfg.tp_extend_amount_r
                                
                                if p.type == 0:  # BUY
                                    new_tp = p.tp + extend_distance
                                else:  # SELL
                                    new_tp = p.tp - extend_distance
                                
                                modify_request = {
                                    "action"  : mt5.TRADE_ACTION_SLTP,
                                    "symbol"  : p.symbol,
                                    "position": p.ticket,
                                    "sl"      : p.sl,
                                    "tp"      : new_tp,
                                    "magic"   : self.cfg.magic,
                                }
                                result = mt5.order_send(modify_request)
                                if result and result.retcode == mt5.TRADE_RETCODE_DONE:
                                    log.info(f"🚀 [{p.symbol}] TP EXTENDIDO #{extensions+1}: "
                                             f"{p.tp:.5f} → {new_tp:.5f} | RSI: {rsi_now:.1f}")
                                    self._tp_extensions[p.ticket] = extensions + 1
            
            # ════════════════════════════════════════════════
            # NIVEL 5: TRAILING ATR (después de TP1)
            # ════════════════════════════════════════════════
            if self.cfg.trailing_enabled and self._tp1_hit.get(p.ticket, False):
                df = self._get_df(p.symbol, n=50)
                if df is not None:
                    atr = self._calc_atr(df, self.cfg.atr_period)
                    trail_distance = atr * self.cfg.trailing_atr_mult
                    
                    if p.type == 0:  # BUY
                        new_sl = current_price - trail_distance
                        sl_better = new_sl > p.sl
                    else:  # SELL
                        new_sl = current_price + trail_distance
                        sl_better = new_sl < p.sl
                    
                    if sl_better:
                        self._modify_sl(p, new_sl, f"📈 Trailing ATR")
    
    def _modify_sl(self, p, new_sl: float, reason: str = ""):
        """Helper: modifica SL de una posición con logging."""
        modify_request = {
            "action"  : mt5.TRADE_ACTION_SLTP,
            "symbol"  : p.symbol,
            "position": p.ticket,
            "sl"      : new_sl,
            "tp"      : p.tp,
            "magic"   : self.cfg.magic,
        }
        result = mt5.order_send(modify_request)
        if result and result.retcode == mt5.TRADE_RETCODE_DONE:
            log.info(f"{reason} [{p.symbol}] SL → {new_sl:.5f}")

    # ──────────────────────────────────────────────────
    #  CONTROL DE DAILY LOSS
    # ──────────────────────────────────────────────────
    
    def _check_daily_reset(self):
        """Resetea balance inicial cada día."""
        from datetime import timezone
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        if today != self._dia_actual:
            info = mt5.account_info()
            if info:
                self._initial_balance = info.balance
                self._dia_actual = today
                log.info(f"📅 Nuevo día: {today} | Balance inicial: ${info.balance:.2f}")

    # ──────────────────────────────────────────────────
    #  LOOP PRINCIPAL
    # ──────────────────────────────────────────────────
    
    def run(self):
        if not self._connect():
            return
        
        log.info("═" * 75)
        log.info("🎯 DIVERGENCE HUNTER BOT — v1.1.24 (H4 REACTIVATED)")
        log.info("═" * 75)
        
        # Banner de MODE muy visible
        if self.cfg.MODE == "REAL":
            log.warning("⚠️ " * 25)
            log.warning("⚠️                    MODO: CUENTA REAL                       ⚠️")
            log.warning("⚠️           DINERO REAL EN JUEGO — Risk: {:.1f}%             ⚠️".format(self.cfg.risk_pct))
            log.warning("⚠️ " * 25)
        else:
            log.info("🟢 MODO: DEMO (testing, no hay dinero real en juego)")
        
        log.info("─" * 75)
        log.info(f"Símbolos      : {len(self.cfg.symbols)} instrumentos")
        log.info(f"Timeframe     : H1 (institutional sweet spot)")
        log.info(f"Setups        : DIVERGENCE + TURTLE_SOUP + EXHAUSTION")
        log.info(f"Risk          : {self.cfg.risk_pct}% / trade")
        log.info(f"Max trades    : {self.cfg.max_trades} (max {self.cfg.max_per_direction}/dir)")
        log.info(f"Daily loss    : -{self.cfg.daily_loss_limit}% stop")
        log.info(f"Weekly loss   : -{self.cfg.weekly_loss_limit}% stop")
        log.info(f"Horario       : {self.cfg.operate_start_hour}:00-{self.cfg.operate_end_hour}:00 UTC")
        log.info(f"Slippage max  : {self.cfg.max_slippage_pts} puntos")
        log.info(f"Anti-cluster  : {self.cfg.min_minutes_between_trades} min entre trades")
        log.info(f"SL ATR mult   : {self.cfg.sl_atr_mult}x")
        log.info(f"TP1: 1:{self.cfg.tp1_r_multiple} ({self.cfg.tp1_close_pct*100:.0f}% lote) | "
                 f"TP2: 1:{self.cfg.tp2_r_multiple}")
        log.info("═" * 75)
        log.info("✅ BOT INICIADO")
        
        from datetime import timezone
        self._dia_actual = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        ciclo = 0
        
        try:
            while True:
                ciclo += 1
                ahora = datetime.now().strftime("%H:%M:%S")
                log.info(f"\n[CICLO {ciclo}] {ahora}")
                
                # Check daily reset
                self._check_daily_reset()
                
                # Filtro de horario
                if not self._is_trading_hours():
                    log.info(f"🌙 Fuera de horario operativo — solo monitoreando posiciones")
                    self._manage_positions()
                    time.sleep(self.cfg.scan_seconds)
                    continue
                
                # Info de cuenta
                info = mt5.account_info()
                pos = mt5.positions_get()
                pos_bot = [p for p in pos if p.magic == self.cfg.magic] if pos else []
                log.info(f"── Trades: {len(pos_bot)}/{self.cfg.max_trades} | "
                         f"Equity: ${info.equity:.2f} | Balance: ${info.balance:.2f} ──")
                
                # Gestionar posiciones existentes (TP1/BE/Trailing)
                self._manage_positions()
                
                # Buscar nuevas señales en cada símbolo
                for symbol in self.cfg.symbols:
                    try:
                        if not self._can_open_symbol(symbol):
                            continue
                        
                        # Evaluar señal
                        sig = self._evaluate_signal(symbol)
                        if not sig:
                            continue
                        
                        # Evitar señal duplicada en la misma vela
                        df = self._get_df(symbol, n=2)
                        if df is None:
                            continue
                        current_bar = int(df["time"].iloc[-1].timestamp())
                        if current_bar == self._last_bar.get(symbol):
                            continue
                        
                        # Log señal detectada (v1.1.8: muestra RSI swing si aplica)
                        rsi_now = sig['rsi']
                        details = sig.get('details', {})
                        # Para DIVERGENCE el RSI del swing reciente es 'rsi2'
                        # Para TURTLE_SOUP y EXHAUSTION, 'rsi' es el de la vela actual (mismo)
                        rsi_swing = details.get('rsi2', details.get('rsi', rsi_now))
                        if sig['setup_type'] == 'DIVERGENCE':
                            log.info(f"🎯 [{symbol}] SEÑAL {sig['direction']} | "
                                     f"Setup: {sig['setup_type']} | "
                                     f"RSI swing: {rsi_swing:.1f} | RSI now: {rsi_now:.1f}")
                        else:
                            log.info(f"🎯 [{symbol}] SEÑAL {sig['direction']} | "
                                     f"Setup: {sig['setup_type']} | RSI: {rsi_now:.1f}")
                        
                        # Check si podemos abrir (v1.1.1: con symbol para correlación)
                        can_open, reason = self._can_open_trade(sig['direction'], symbol=symbol)
                        if not can_open:
                            log.warning(f"⛔ [{symbol}] BLOQUEADA: {reason}")
                            continue
                        
                        # Abrir orden + actualizar tracker de símbolos (v1.1.1)
                        self._last_bar[symbol] = current_bar
                        self._last_trade_per_symbol[symbol] = time.time()
                        self._place_order(sig)
                    
                    except Exception as e:
                        log.error(f"❌ [{symbol}] Error evaluando: {e}")
                
                time.sleep(self.cfg.scan_seconds)
        
        except KeyboardInterrupt:
            log.info("\n🛑 Bot detenido por usuario")
        except Exception as e:
            log.error(f"❌ Error crítico: {e}")
        finally:
            mt5.shutdown()
            log.info("MT5 desconectado")


# ═══════════════════════════════════════════════════════════════════════════
#  EJECUCIÓN
# ═══════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    bot = DivergenceHunterBot(Config())
    bot.run()
