---
group: 0
kind: 210
id: "0xE51E8AE0"
---
## EVENT_SHOCKING_PLAYER_WITHIN_LOCKDOWN_REGION

| | |
|---|---|
| Id | `0xE51E8AE0` |
| Group | 0 |
| Kind (xboxsx-930) | 210 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLAYER_WITHIN_LOCKDOWN_REGION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 209 [EVENT_SHOCKING_PLAYER_PRONE](EVENT_SHOCKING_PLAYER_PRONE.md), kind 211 [EVENT_SHOCKING_POTENTIAL_BLAST](EVENT_SHOCKING_POTENTIAL_BLAST.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
