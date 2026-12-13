# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-guardian/main/res/icon.png' width='50' height='50' style='vertical-align:bottom'/> Guardian

An [OpenVoiceOS](https://openvoiceos.org) skill for your privacy, by voice:
it tells what the assistant sent out on the network today and who hears
what you say, and it switches the device offline ("local only") so nothing
you say leaves it, and back online. Privacy as something you can ask about
and switch, not just a setting.

It is made for [Emkay](https://github.com/emkay-voice/emkay), OpenVoiceOS in
the browser, which keeps a log of everything it contacts (⚙ → Guardian in
its menu) and can run local only. The skill reads that log, and asks the
device's PHAL plugin to switch; other devices can answer the same messages.

## Usage

```
"What did you send out today?"   "Hvad har du sendt ud i dag?"
"Who hears what I say?"          "Hvem hører hvad jeg siger?"
"What just happened?"            "Hvad skete der lige?"
"Show me how you understood it"  "Vis mig hvordan du forstod det"
"Go offline" / "Go online"       "Gå offline" / "Gå online"
"Privacy on" / "Privacy off"     "Privatliv til" / "Privatliv fra"
"Block the internet"             "Luk for internettet"
"Are you online?"                "Er du online?"
```

- **What went out today**: the services contacted today, most used first,
  with how many times ("Wikipedia 3 times, the voice 2 times and
  blog.openvoiceos.org once"). The assistant's own site files are left out:
  they are the assistant itself, not something sent out.
- **What just happened**: the last thing you said, which skill took it and
  as which intent, what it answered, and what went out on the network
  meanwhile ("I heard “what time is it”. The date time skill took it, as
  what time is it. It answered: It's 10 past 1. Nothing left the device.").
  The spoken version of what ovos-tui-client and Emkay's *What's
  happening?* show – for a device without a screen too. It follows the bus,
  which every OpenVoiceOS has (what was said, the `ovos.intent.matched`
  notification, who spoke); the network part needs the log. Per session, so
  each device hears about its own last question, for half an hour.
- **Show me how you understood it**: on an assistant with an x-ray screen
  (Emkay, `emkay.xray.*` – see
  [docs/xray.md](https://github.com/emkay-voice/emkay/blob/main/docs/xray.md)),
  the sentence before is shown step by step: what was heard, each pipeline
  stage with how sure it was and who won, what left the house, and which
  voice answered. Where nothing answers `emkay.xray.ping`, Guardian says
  what happened instead, as above.
- **Who hears me**: where speech recognition happens. From the STT plugin
  in the configuration: on the device (Whisper, Røst, Vosk …), the
  browser's own recognition (Google in Chrome, Apple in Safari), or a
  server, named from the log when it has been used today.

In all twelve languages Emkay ships: English, Danish, German, Dutch, French,
Spanish, Italian, Portuguese (BR and PT), Catalan, Galician and Basque. The
translations other than English and Danish are in
[`tools/translations.py`](https://github.com/emkay-voice/ovos-skill-guardian/blob/main/tools/translations.py) and, for *what just
happened*, [`tools/what_happened.py`](https://github.com/emkay-voice/ovos-skill-guardian/blob/main/tools/what_happened.py), so they can be
reviewed in one place.

## The log

One JSON object per request, one per line, in
`~/.local/state/emkay/network.jsonl` (setting `log_path`):

```json
{"t": 1794863530091, "host": "stt.openvoiceos.pt", "method": "POST", "status": 200, "bytes": 52, "who": "ovos-stt-plugin-server", "kind": "stt", "service": "speech recognition (OpenVoiceOS server)"}
```

The format is described in Emkay's
[docs/network-log.md](https://github.com/emkay-voice/emkay/blob/main/docs/network-log.md).
It is not tied to Emkay: on any OpenVoiceOS install, anything that writes
these lines can feed this skill. Where nothing does, the skill says it keeps
no log, and still answers who hears you from the configuration.

Nothing in the log says what was asked: only when, which host, the method,
the status, the size and who asked.

## Local only

"Go offline", "go online" and "are you online?" switch the device to *local
only*, where nothing you say leaves it (emkay-voice/emkay#23). The skill only
asks; a PHAL plugin does the work for its hardware, so other devices can
offer the same by answering the same messages:

    ovos.local_only          {"enabled": bool}
    ovos.local_only.status   {}
    -> <type>.response       {"enabled": bool, "stt": module, "tts": module}
    ovos.local_only.changed  {"enabled": bool, "stt": module, "tts": module}

In Emkay, [ovos-phal-plugin-browser](https://github.com/emkay-voice/ovos-phal-plugin-browser)
answers them: speech recognition and the voice move into the phone, the
network layer refuses everything but Emkay's own site and the model and voice
downloads, and a small shield on the screen says it is offline. Where no PHAL
answers, the skill says this device can't switch.

### Online for one question

When the device is local only and a question could not be answered because
something it needed was refused, Guardian offers to go online for that one
question:

    "What's the weather?"
    "Apologies. I can't get weather forecasts as of now."
    "That needs the internet, and I'm offline. Shall I go online for a moment and try again?"
    "Yes."
    "Right now, it's 4 degrees and cloudy in Copenhagen …"
    "I'm offline again."

It asks only when both are true for the turn:

- something was **refused**: an `ovos.network.request` entry with
  `"blocked": true` (the device's local only, e.g. Emkay or
  ovos-PHAL-plugin-netpolicy) or `"status": 0` (ovos-network-log: no answer);
- there was **no real answer**: nobody understood the question, nothing was
  said, the skill's handler failed, or the skill's dialog says it could not
  (a name like `cant_get_forecast`, `error_no_internet`).

A question answered from what is on the device – the offline wiki answering
while Wikipedia was refused – is left alone. Yes: local only goes off, the
question is asked again on the bus in the same session (marked
`"guardian_retry": true` in its context), and when it has been handled –
or after a minute, whatever happens – local only goes back on. The setting
`offer_online_retry` turns the offer off.

## In the control panel

With [ovos-control-panel](https://github.com/OpenVoiceOS/ovos-control-panel) on the device, the skill brings
its own page, **Privacy**, with the everyday pages. The page is described in `controlpanel.json`, and its
words are in `locale/<lang>/controlpanel.json`: the panel draws it, and no code of the skill runs in the panel.
It shows:

- who hears you and who speaks: the plugin, whether it works on the device, in the browser or on a server, and
  the servers speech went to today;
- local only, with a button to switch it on and off, when the device can;
- what went out today, yesterday or in the last 7 days: service by service, with how many times, who asked and
  when, and the newest 200 requests, which you can narrow down to one skill. Requests refused in local only are listed by themselves.

It is in all of the skill's languages.

### The messages behind it

| Message | Data | Answer (`<message>.response`) |
|---|---|---|
| `ovos.guardian.network` | `since`, `until` (seconds since 1970; today by default), `limit` | `has_log`, `services` (kind, service, count, blocked, hosts, who, last), `entries` (newest first), `total` |
| `ovos.guardian.status` | | `stt` and `tts` (module, where: device/browser/server, hosts today), `local_only` (`{"enabled"}`, or `null` when the device cannot), `has_log` |

The page switches local only with `ovos.local_only` itself, as "go offline" does.

## Settings

| setting | default |
|---|---|
| `log_path` | `~/.local/state/emkay/network.jsonl` |
| `offer_online_retry` | `true`: offer to go online for one question that needs it |

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-guardian/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
