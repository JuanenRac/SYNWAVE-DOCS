# =============================================================================
# SYNWAVE - tools/readme_src/maturity.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The words for the maturity of a manifest, and what has been seen on real hardware (evidence `bench` or `field`).

The order of the languages is the one of every list here: en, es, de, fr, it, ja, zh, pt.
"""
_ORDER = ("en", "es", "de", "fr", "it", "ja", "zh", "pt")


def _words(*texts: str) -> dict[str, str]:
    assert len(texts) == len(_ORDER)
    return dict(zip(_ORDER, texts))


ON_HARDWARE = ("bench", "field")

MATURITY = {
    "scaffolding": _words("Scaffolding", "Fase inicial", "Frühe Phase", "Phase initiale", "Fase iniziale", "初期段階", "初期阶段", "Fase inicial"),
    "functional": _words("Functional", "Funcional", "Funktionsfähig", "Fonctionnel", "Funzionante", "動作する段階", "可用", "Funcional"),
    "established": _words("Established", "Consolidado", "Etabliert", "Établi", "Consolidato", "定着", "成熟", "Consolidado"),
    "production": _words("Production", "Producción", "Produktiv", "Production", "Produzione", "本番運用", "生产就绪", "Produção"),
}

# For every repository whose evidence is bench or field: the honest sentence that replaces the general one.
BENCH = {
    "SYNWAVE-HMI": _words(
        "This repository is at an early stage. On a bench, only this has been seen on real hardware: written over USB to a 7 inch ESP32-P4 display, the screen starts, shows its pages and responds. There is no transmitter, FPGA or RF hardware behind it, so no value on the screen is a measurement, and there is no driver for the real LED strips.",
        "Este repositorio está en una fase inicial. En banco, en hardware real solo se ha visto esto: grabado por USB en una pantalla ESP32-P4 de 7 pulgadas, arranca, muestra sus páginas y responde. No hay transmisor, FPGA ni hardware de RF detrás, así que ningún valor de la pantalla es una medida, y no hay controlador para las tiras LED reales.",
        "Dieses Repository ist in einer frühen Phase. Am Prüftisch wurde auf echter Hardware nur dies beobachtet: per USB auf ein 7-Zoll-Display mit ESP32-P4 geschrieben, startet der Bildschirm, zeigt seine Seiten und reagiert. Dahinter gibt es weder Sender noch FPGA noch HF-Hardware, daher ist kein Wert auf dem Bildschirm eine Messung, und für die echten LED-Streifen gibt es keinen Treiber.",
        "Ce dépôt en est à ses débuts. Au banc, voici la seule chose vue sur du matériel réel : écrit par USB sur un écran ESP32-P4 de 7 pouces, il démarre, affiche ses pages et répond. Il n'y a ni émetteur, ni FPGA, ni matériel RF derrière : aucune valeur à l'écran n'est une mesure, et il n'existe pas de pilote pour les vrais rubans de LED.",
        "Questo repository è in una fase iniziale. Al banco, su hardware reale si è visto solo questo: scritto via USB su un display ESP32-P4 da 7 pollici, si avvia, mostra le sue pagine e risponde. Dietro non ci sono trasmettitore, FPGA né hardware RF, quindi nessun valore sullo schermo è una misura, e non c'è un driver per le strisce LED reali.",
        "このリポジトリは初期段階です。ベンチの実機で確認できたのは次のことだけです。USB で 7 インチの ESP32-P4 ディスプレイに書き込むと、起動してページを表示し、応答します。背後に送信機、FPGA、RF ハードウェアはないため、画面の値はどれも測定値ではありません。実際の LED テープ用のドライバーもありません。",
        "本仓库处于初期阶段。在测试台上，真实硬件上只确认过这一点：通过 USB 写入 7 英寸 ESP32-P4 屏幕后，它能启动、显示页面并作出响应。其后没有发射机、FPGA 或射频硬件，因此屏幕上的任何数值都不是实测值，也还没有真实 LED 灯带的驱动。",
        "Este repositório está numa fase inicial. Em bancada, em hardware real só se viu isto: gravado por USB num ecrã ESP32-P4 de 7 polegadas, arranca, mostra as suas páginas e responde. Não há emissor, FPGA nem hardware de RF por trás, por isso nenhum valor no ecrã é uma medição, e não há controlador para as fitas LED reais."),
    "SYNWAVE-SERVER": _words(
        "This repository is at an early stage. On a bench, it runs on a Raspberry Pi Compute Module 5. The radio part is simulated: there is no FPGA, RF stage or transmitter, and nothing is transmitted.",
        "Este repositorio está en una fase inicial. En banco, funciona en una Raspberry Pi Compute Module 5. La parte de radio es simulada: no hay FPGA, etapa de RF ni transmisor, y no se transmite nada.",
        "Dieses Repository ist in einer frühen Phase. Am Prüftisch läuft es auf einem Raspberry Pi Compute Module 5. Der Funkteil ist simuliert: Es gibt weder FPGA noch HF-Stufe noch Sender, und nichts wird gesendet.",
        "Ce dépôt en est à ses débuts. Au banc, il fonctionne sur un Raspberry Pi Compute Module 5. La partie radio est simulée : il n'y a ni FPGA, ni étage RF, ni émetteur, et rien n'est émis.",
        "Questo repository è in una fase iniziale. Al banco, funziona su un Raspberry Pi Compute Module 5. La parte radio è simulata: non ci sono FPGA, stadio RF né trasmettitore, e nulla viene trasmesso.",
        "このリポジトリは初期段階です。ベンチでは Raspberry Pi Compute Module 5 上で動作しています。無線部分はシミュレーションで、FPGA、RF 段、送信機はなく、何も送信されません。",
        "本仓库处于初期阶段。在测试台上，它运行于 Raspberry Pi Compute Module 5。无线部分为模拟：没有 FPGA、射频级或发射机，不会发射任何信号。",
        "Este repositório está numa fase inicial. Em bancada, funciona num Raspberry Pi Compute Module 5. A parte de rádio é simulada: não há FPGA, andar de RF nem emissor, e nada é transmitido."),
    "SYNWAVE-STUDIO": _words(
        "This repository is at an early stage. On a bench, it runs on a Raspberry Pi Compute Module 5 next to SYNWAVE-SERVER. The radio part is simulated: there is no FPGA, RF stage or transmitter, and nothing is transmitted.",
        "Este repositorio está en una fase inicial. En banco, funciona en una Raspberry Pi Compute Module 5 junto a SYNWAVE-SERVER. La parte de radio es simulada: no hay FPGA, etapa de RF ni transmisor, y no se transmite nada.",
        "Dieses Repository ist in einer frühen Phase. Am Prüftisch läuft es auf einem Raspberry Pi Compute Module 5 neben SYNWAVE-SERVER. Der Funkteil ist simuliert: Es gibt weder FPGA noch HF-Stufe noch Sender, und nichts wird gesendet.",
        "Ce dépôt en est à ses débuts. Au banc, il fonctionne sur un Raspberry Pi Compute Module 5 à côté de SYNWAVE-SERVER. La partie radio est simulée : il n'y a ni FPGA, ni étage RF, ni émetteur, et rien n'est émis.",
        "Questo repository è in una fase iniziale. Al banco, funziona su un Raspberry Pi Compute Module 5 accanto a SYNWAVE-SERVER. La parte radio è simulata: non ci sono FPGA, stadio RF né trasmettitore, e nulla viene trasmesso.",
        "このリポジトリは初期段階です。ベンチでは SYNWAVE-SERVER と同じ Raspberry Pi Compute Module 5 上で動作しています。無線部分はシミュレーションで、FPGA、RF 段、送信機はなく、何も送信されません。",
        "本仓库处于初期阶段。在测试台上，它与 SYNWAVE-SERVER 一起运行于 Raspberry Pi Compute Module 5。无线部分为模拟：没有 FPGA、射频级或发射机，不会发射任何信号。",
        "Este repositório está numa fase inicial. Em bancada, funciona num Raspberry Pi Compute Module 5 junto ao SYNWAVE-SERVER. A parte de rádio é simulada: não há FPGA, andar de RF nem emissor, e nada é transmitido."),
}
