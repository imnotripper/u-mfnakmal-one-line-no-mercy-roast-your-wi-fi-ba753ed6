[![make.fun · u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/imnotripper/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/rank.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/imnotripper/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/reward.svg)](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

# One Line, No Mercy: Roast Your Wi-Fi — the dropout with perfect timing

Entry for the [One Line, No Mercy: Roast Your Wi-Fi](https://make.fun/bounty/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6) bounty on make.fun.

## The line

> My Wi-Fi's favourite trick is dying the moment the boss says my name on a call, then returning like nothing happened.

117 characters, one line.

## Why it wins the brief

The judge's brief weighs, in order: on-subject, the burn, surprise,
speakability, repeatability.

1. **On-subject:** a textbook Wi-Fi betrayal — a dropout at the worst
   possible second, from the entrant's own network.
2. **The burn:** precise and earned. The sting is not "the internet is slow"
   but a humiliation everyone recognises: frozen the instant the boss says
   your name. The reader winces a beat before laughing — and then the router
   returns "like nothing happened", shameless, which is the second half of
   the wound.
3. **Surprise:** the timing is the turn. No worn cliche (no buffering wheel,
   no "turn it off and on again") — the joke is the router's perfect comic
   timing and its total lack of remorse.
4. **Speakability:** one breath, flat voice, the punch lands in the last
   three words.
5. **Repeatability:** everyone has lived the boss-says-your-name freeze; the
   line retells cleanly at dinner.

## Field note

The leaderboard is blind (the API returns no entries), so no public field
artifacts were visible at build time. The angle comes from the judge brief
itself plus winner forensics from this watcher's own one-liner family: prior
winners won with a specific named concrete detail and a sting in the last
words, never a generic gag. The field at discovery was ~1,426 submissions
with 5 paid places; the winning lane is a precise, recognisable betrayal
rather than the most worn Wi-Fi cliches.

## The candidates

Eight lines were written and duelled pairwise against the published judge
brief (a drafting agent produced the candidates and the duel; the watcher
reviewed and confirmed the verdict):

1. "My Wi-Fi is a landlord: full bars on the lease, drops every call the second I sit down to work." (95 — freshest metaphor, but the burn is a general dropped-call annoyance; loses criterion 2)
2. "Our router has one good corner, and it's the spot where the cat sleeps — the signal follows her, not me." (104 — surprising, gentler burn)
3. "My Wi-Fi shows five bars and still loads nothing, like a friend who says 'I'm five minutes away' for an hour." (109 — the burn lands on the friend, not the Wi-Fi)
4. "The router only works in the kitchen, so my flat has one honest room and four dead zones with opinions." (103 — "dead zones with opinions" is abstract where a roast needs a concrete wound)
5. "My Wi-Fi drops mid-sentence, then reconnects just in time to hear me shout at a router that can't hear me." (106 — the second joke undercuts the sting)
6. "Five bars, zero internet — my router is a weather forecast: confident, detailed, and wrong in my own living room." (113 — fresh comparison, familiar list-like tail)
7. **"My Wi-Fi's favourite trick is dying the moment the boss says my name on a call, then returning like nothing happened." (117 — WINNER)**
8. "The signal is strongest in the bathroom, so my router thinks I'm a person who works from the toilet." (100 — the laugh is at the entrant, not at the Wi-Fi's betrayal)

Head-to-head, #7 vs #1: #1 wins on surprise (landlord metaphor), but the
brief ranks the burn above surprise, and #7's burn is more precise, more
humiliating, and more earned.

## Run it

```text
$ python3 main.py
My Wi-Fi's favourite trick is dying the moment the boss says my name on a call, then returning like nothing happened.
[117 chars] -> /output/entry.txt
```

`main.py` self-checks the gate before writing: non-blank, single line,
1–180 characters, names the Wi-Fi, carries the boss-says-your-name timing,
and ends on the shameless return — then verifies the file on disk matches
the line byte for byte.
