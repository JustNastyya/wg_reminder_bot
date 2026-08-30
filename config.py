TZ_NAME = "Europe/Berlin"
MILESTONE_HOUR = 7

DATE_FORMAT = "%d.%m.%Y"
POSSIBLE_WER = ["ana", "klara", "all"]

CHAT_IDS = {
    "ana": "746414439",
    "klara": "1994099843",
}

HELP_TEXT = """Folgendes:
/help - du keigst diese Nachricht
/add_reminder - erstelle einen neuen reminder
/get_all_reminders - du kriegst ne Liste aus allen reminders
"""

DATE_TEXT = """
Na, lets go. Erstmal das Datum, im Format:
\n 01.01.2026 (DD.MM.YYYY)
\n(schreibe 'fuck off' wenn du doch keinen reminder willst)
"""

PERSON_TEXT = """
Gut. Und an wen? (wähle aus 'ana', 'klara', 'all')
\n(schreibe 'fuck off' wenn du doch keinen reminder willst)
"""

DESCRIPTION_TEXT = """
Und was ist der reminder?
\n(schreibe 'fuck off' wenn du doch keinen reminder willst)
"""

FALSCHER_DATUM_TEXT = """
Nope. Datum im Format DD.MM.YYYY
\n(schreibe 'fuck off' wenn du doch keinen reminder willst)
"""

FALSCHER_AN_WEN_TEXT = """
HIER SOLL ENTWEDER ANA, KLARA ODER ALL REIN
\n (schreibe 'fuck off' wenn du doch keinen reminder willst)
"""

OK_BYE_TEXT = "Na gut, chill, ist okay"

START_REPLY = "Hey ho du, hoe"
SAVED_REPLY = "gut, ich hab gespeichert"
NO_REMINDERS_REPLY = "gibts keine."

MILESTONE_TEXTS = {7: "In 7 Tagen", 2: "In 2 Tagen", 1: "Morgen", 0: "Heute"}

UNBEKANNT = [
    "Ich hab 0 plan wat dat ist",
    "du kannst immer /help schreiben und rausfinden, was ich kann",
    "das war gemein",
    "wtf",
    "JUST LEAVE ME ALONE",
    "du musst zur therapie",
    "SPAMM MICH NET ZU",
    "okay, lass uns dann einfach reden. Wetter?"
]