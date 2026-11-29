---
group: 0
kind: 253
id: "0xE770188C"
---
## EVENT_CRIME_WITNESSED

| | |
|---|---|
| Id | `0xE770188C` |
| Group | 0 |
| Kind (xboxsx-930) | 253 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CRIME_WITNESSED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 252 [EVENT_SHOCKING_PLAYER_DUEL](EVENT_SHOCKING_PLAYER_DUEL.md), kind 254 [EVENT_POTENTIAL_CRIME](EVENT_POTENTIAL_CRIME.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
