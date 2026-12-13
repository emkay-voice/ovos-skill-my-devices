# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-my-devices/main/icon.png' width='50' height='50' style='vertical-align:bottom'/> My devices

Ask the assistant about the other devices it shares with – the work PC, the
living room, the old tablet in the bedroom.

Your devices are **synced, not connected**
([ovos-PHAL-plugin-sync](https://github.com/emkay-voice/ovos-PHAL-plugin-sync)):
each one looks for news from the others every minute when it can reach
them. With this skill you can ask it to look right now, and hear how it
stands.

Made for [Emkay](https://github.com/emkay-voice/emkay) – where it goes with
"My Emkay" and [my.emkay.ai](https://github.com/emkay-voice/my) – and works
on any OpenVoiceOS with the sync plugin.

## Examples

- *"Sync with my other devices"* – *"I'll get the news from your other
  devices … Done. I'm in step with the living room and the work PC."*
- *"When did you last sync?"* – *"I was last in step with the others 3
  minutes ago."*
- *"Which devices are you together with?"*

When the device does not share yet, it tells you where to set it up
(control panel → My devices); when it cannot reach the others, it says so
and carries on – being offline is normal for a device that is synced, not
connected.

## Languages

All Emkay languages: Catalan, Danish, Dutch, English, Basque, French,
Galician, German, Italian, Portuguese (Portugal and Brazil) and Spanish.
The sentences are in `tools/languages.py`, one place to review and correct;
`python tools/languages.py` writes `locale/`.

## How

Only the sync plugin's messages on the bus: `ovos.sync.status` and
`ovos.sync.now`. No settings, no network of its own.

## Questions and ideas

Ask, share an idea or show what you made in [Store & Skills](https://github.com/orgs/emkay-voice/discussions/categories/store-skills) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-skill-my-devices/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained
by Andreas Lorensen.
