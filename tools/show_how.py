"""Writes "show me how you understood it" (show_how.intent and
xray_showing.dialog) in all of Emkay's languages, so they can be reviewed
and corrected in one place. Run from the repository root:

    python tools/show_how.py
"""
import json
from pathlib import Path

#: lang: (intent lines, dialog lines, example for skill.json)
T = {
"en-US": (['show me how you understood (that|it)', 'how did you understand (that|it)', 'show me what you (heard|understood)', '(show|open) (the|your) x-ray', 'x-ray (that|it)', 'show me how you (got|worked out) that'],
  ['Here is how I understood it.', 'Look – this is how I understood it.'],
  'Show me how you understood it'),
"da-DK": (['vis mig hvordan du forstod (det|den)', 'hvordan forstod du (det|den)', 'vis mig hvad du (hørte|forstod)', '(vis|åbn) (røntgen|røntgenbilledet)', 'røntgen (det|den)', 'vis mig hvordan du fandt ud af det'],
  ['Her kan du se, hvordan jeg forstod det.', 'Se – sådan forstod jeg det.'],
  'Vis mig hvordan du forstod det'),
"de-DE": (['zeig mir wie du (das|es) verstanden hast', 'wie hast du (das|es) verstanden', 'zeig mir was du (gehört|verstanden) hast', '(zeig|öffne) (das|dein) röntgenbild'],
  ['Hier siehst du, wie ich es verstanden habe.'],
  'Zeig mir, wie du es verstanden hast'),
"sv-SE": (['visa mig hur du förstod (det|den)', 'hur förstod du (det|den)', 'visa mig vad du (hörde|förstod)', '(visa|öppna) röntgen'],
  ['Här kan du se hur jag förstod det.'],
  'Visa mig hur du förstod det'),
"nb-NO": (['vis meg hvordan du forsto (det|den)', 'hvordan forsto du (det|den)', 'vis meg hva du (hørte|forsto)', '(vis|åpne) røntgen'],
  ['Her kan du se hvordan jeg forsto det.'],
  'Vis meg hvordan du forsto det'),
"nl-NL": (['laat zien hoe je (dat|het) begreep', 'hoe heb je (dat|het) begrepen', 'laat zien wat je (hoorde|begreep)', '(toon|open) (de|je) röntgen'],
  ['Hier zie je hoe ik het begreep.'],
  'Laat zien hoe je het begreep'),
"fr-FR": (["montre-moi comment tu l'as compris", 'comment as-tu compris (ça|cela)', 'montre-moi ce que tu as (entendu|compris)', '(montre|ouvre) la radiographie'],
  ["Voici comment je l'ai compris."],
  "Montre-moi comment tu l'as compris"),
"es-ES": (['muéstrame cómo lo entendiste', 'cómo lo entendiste', 'muéstrame lo que (oíste|entendiste)', '(muestra|abre) (los|tus) rayos x'],
  ['Aquí puedes ver cómo lo entendí.'],
  'Muéstrame cómo lo entendiste'),
"it-IT": (["mostrami come l'hai capito", "come l'hai capito", 'mostrami cosa hai (sentito|capito)', '(mostra|apri) (i|la) raggi x'],
  ["Ecco come l'ho capito."],
  "Mostrami come l'hai capito"),
"pt-PT": (['mostra-me como entendeste (isso|isto)', 'como entendeste (isso|isto)', 'mostra-me o que (ouviste|entendeste)', '(mostra|abre) o raio-x'],
  ['Aqui podes ver como entendi.'],
  'Mostra-me como entendeste isso'),
"pt-BR": (['me mostre como você entendeu (isso|isto)', 'como você entendeu (isso|isto)', 'me mostre o que você (ouviu|entendeu)', '(mostre|abra) o raio-x'],
  ['Aqui você vê como eu entendi.'],
  'Me mostre como você entendeu isso'),
"ca-ES": (["mostra'm com ho has entès", 'com ho has entès', "mostra'm què has (sentit|entès)", '(mostra|obre) els raigs x'],
  ['Aquí pots veure com ho he entès.'],
  "Mostra'm com ho has entès"),
"gl-ES": (['amósame como o entendiches', 'como o entendiches', 'amósame o que (oíches|entendiches)', '(amosa|abre) os raios x'],
  ['Aquí podes ver como o entendín.'],
  'Amósame como o entendiches'),
"eu-ES": (['erakutsi nola ulertu duzun', 'nola ulertu duzu hori', 'erakutsi zer (entzun|ulertu) duzun', '(erakutsi|ireki) x izpiak'],
  ['Hemen ikus dezakezu nola ulertu dudan.'],
  'Erakutsi nola ulertu duzun'),
}

for lang, (intent, dialog, example) in T.items():
    loc = Path("locale", lang)
    (loc / "show_how.intent").write_text("\n".join(intent) + "\n", encoding="utf-8")
    (loc / "xray_showing.dialog").write_text("\n".join(dialog) + "\n", encoding="utf-8")
    sj = loc / "skill.json"
    meta = json.loads(sj.read_text(encoding="utf-8"))
    if example not in meta["examples"]:
        meta["examples"].append(example)
    sj.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("ok")
