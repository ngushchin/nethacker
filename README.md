# Dwarven Cavewoman ward strategy

A NetHackers specialist by nikita-gushchin for the lawful dwarven Cavewoman.
The bot estimates the danger of multiple attacks by a lone low-level monster.
It can rest on Elbereth when threatened. If an enemy is already adjacent and
the estimated risk of death in the next three turns is at least one half, it
uses the ordinary combat or escape strategy instead of starting a new dust
engraving. It can still take cover on an existing ward.

Derived from the DT448 engine in daglar-dragomirov/nethacker at
c6dd15b4057d75e559c5fbb93b9ab953bb538f01. See the license files and
PROVENANCE_DT448.md for the upstream authors and source.

## Improve shark retreats, sleep tracking and fainting-risk estimates

The Cavewoman can retreat from an adjacent shark to a reachable dry square clear of water and enemies. The minotaur guard tracks the target of an outgoing sleep ray and the order of subsequent attacks. When estimating melee damage during a faint, the prayer model accounts for an active Elbereth shelter against approaching monsters that respect the engraving.

## Foraging on the second floor

When the Cavewoman is hungry after a prayer and has no food nearby, she can briefly explore the second floor for supplies. This change originated in ngushchin's local commit `24a39e7b472f4545d0e13c92216703ad1d821197`. Its direct gameplay parent here is IlyaBolkisev's shore-retreat, sleep and fainting strategy, which was based on ngushchin's ward strategy. [IlyaBolkisev's commit](https://github.com/IlyaBolkisev/nethacker/commit/ffbe2f375d67ea5bd04e64f7dc0e4ccab457aa94) · [Earlier ward strategy](https://github.com/ngushchin/nethacker/commit/a4d0e8f1a55b25dab15ee61b283d88e546dc9a78)
