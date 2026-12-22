# =============================================================================
# SYNWAVE - tools/readme_src/shots.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The screenshots of each README: a note, then (file in docs/screenshots, width, caption) in order.

Only images made by running the software are listed here; each repository keeps the script that takes them again.
"""
from readme_src.repos import L

TITLE = L("Screenshots", "Capturas de pantalla", "Bildschirmfotos", "Captures d'écran", "Schermate", "スクリーンショット", "屏幕截图", "Capturas de ecrã")

SHOTS = {
    "SYNWAVE-STUDIO": {
        "note": L(
            "Taken from the running Studio against SYNWAVE-SERVER with its simulated subsystem: every value shown is simulated, not a measurement of hardware. `tools/screenshots.mjs` (workflow `Screenshots`) takes them again.",
            "Tomadas del Studio en marcha contra SYNWAVE-SERVER con su subsistema simulado: todos los valores son simulados, no medidas de hardware. `tools/screenshots.mjs` (workflow `Screenshots`) las vuelve a tomar.",
            "Aufgenommen aus dem laufenden Studio gegen SYNWAVE-SERVER mit seinem simulierten Teilsystem: alle Werte sind simuliert, keine Messungen an Hardware. `tools/screenshots.mjs` (Workflow `Screenshots`) nimmt sie neu auf.",
            "Prises sur le Studio en fonctionnement face à SYNWAVE-SERVER et son sous-système simulé : toutes les valeurs sont simulées, ce ne sont pas des mesures sur du matériel. `tools/screenshots.mjs` (workflow `Screenshots`) les reprend.",
            "Prese dallo Studio in esecuzione contro SYNWAVE-SERVER con il suo sottosistema simulato: tutti i valori sono simulati, non misure su hardware. `tools/screenshots.mjs` (workflow `Screenshots`) le riprende.",
            "シミュレートされたサブシステムを持つ SYNWAVE-SERVER に接続して実行中の Studio から撮影したものです。表示される値はすべてシミュレーションであり、ハードウェアの測定値ではありません。`tools/screenshots.mjs`（ワークフロー `Screenshots`）で撮り直せます。",
            "截取自连接到带模拟子系统的 SYNWAVE-SERVER 的运行中 Studio：所示数值均为模拟值，并非硬件测量结果。可用 `tools/screenshots.mjs`（工作流 `Screenshots`）重新截取。",
            "Obtidas do Studio em execução contra o SYNWAVE-SERVER com o seu subsistema simulado: todos os valores são simulados, não são medições de hardware. `tools/screenshots.mjs` (workflow `Screenshots`) volta a obtê-las."),
        "shots": [
            ("sign-in.png", "80%", L("Sign-in with a token", "Inicio de sesión con un token", "Anmeldung mit einem Token", "Connexion avec un jeton", "Accesso con un token", "トークンによるサインイン", "使用令牌登录", "Início de sessão com um token")),
            ("dashboard.png", "90%", L("Dashboard: transmitter status and telemetry (simulated)", "Panel: estado del transmisor y telemetría (simulados)", "Übersicht: Senderstatus und Telemetrie (simuliert)", "Tableau de bord : état de l'émetteur et télémétrie (simulés)", "Cruscotto: stato del trasmettitore e telemetria (simulati)", "ダッシュボード：送信機の状態とテレメトリ（シミュレーション）", "仪表板：发射机状态与遥测（模拟）", "Painel: estado do emissor e telemetria (simulados)")),
            ("dashboard-alarms.png", "90%", L("Dashboard with simulated faults: alarms and RF muted by a fault", "Panel con fallos simulados: alarmas y RF silenciada por un fallo", "Übersicht mit simulierten Fehlern: Alarme und durch Fehler stummgeschaltete HF", "Tableau de bord avec des défauts simulés : alarmes et RF coupée par un défaut", "Cruscotto con guasti simulati: allarmi e RF silenziata da un guasto", "模擬障害のダッシュボード：アラームと障害による RF ミュート", "带模拟故障的仪表板：报警与因故障静音的射频", "Painel com falhas simuladas: alarmes e RF silenciada por uma falha")),
            ("alarms.png", "90%", L("Alarms and events (simulated)", "Alarmas y eventos (simulados)", "Alarme und Ereignisse (simuliert)", "Alarmes et événements (simulés)", "Allarmi ed eventi (simulati)", "アラームとイベント（シミュレーション）", "报警与事件（模拟）", "Alarmes e eventos (simulados)")),
            ("mute-request.png", "90%", L("Request to mute RF, asked for confirmation", "Petición de silenciar la RF, con confirmación", "Anforderung zum Stummschalten der HF mit Bestätigung", "Demande de coupure de la RF avec confirmation", "Richiesta di silenziare la RF con conferma", "確認を求める RF ミュート要求", "射频静音请求及确认", "Pedido para silenciar a RF, com confirmação")),
            ("configuration-transaction.png", "90%", L("Configuration transaction, before the commit", "Transacción de configuración, antes de confirmar", "Konfigurationstransaktion vor dem Übernehmen", "Transaction de configuration, avant validation finale", "Transazione di configurazione, prima del commit", "コミット前の設定トランザクション", "提交前的配置事务", "Transação de configuração, antes de confirmar")),
            ("configuration-complete.png", "90%", L("Configuration transaction completed", "Transacción de configuración completada", "Abgeschlossene Konfigurationstransaktion", "Transaction de configuration terminée", "Transazione di configurazione completata", "完了した設定トランザクション", "已完成的配置事务", "Transação de configuração concluída")),
            ("area-pending.png", "90%", L("One of the areas that are still empty", "Una de las áreas que siguen vacías", "Einer der noch leeren Bereiche", "L'une des zones encore vides", "Una delle aree ancora vuote", "まだ空のエリアの例", "尚为空白的区域之一", "Uma das áreas ainda vazias")),
            ("dashboard-narrow.png", "40%", L("Dashboard on a narrow screen (simulated)", "Panel en una pantalla estrecha (simulado)", "Übersicht auf einem schmalen Bildschirm (simuliert)", "Tableau de bord sur un écran étroit (simulé)", "Cruscotto su uno schermo stretto (simulato)", "狭い画面のダッシュボード（シミュレーション）", "窄屏仪表板（模拟）", "Painel num ecrã estreito (simulado)")),
        ],
    },
}
