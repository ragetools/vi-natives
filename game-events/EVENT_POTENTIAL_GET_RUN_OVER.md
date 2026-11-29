---
group: 0
kind: 115
id: "0xE36E5C71"
---
## EVENT_POTENTIAL_GET_RUN_OVER

| | |
|---|---|
| Id | `0xE36E5C71` |
| Group | 0 |
| Kind (xboxsx-930) | 115 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_GET_RUN_OVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 114 [EVENT_POTENTIAL_BLAST](EVENT_POTENTIAL_BLAST.md), kind 116 [EVENT_POTENTIAL_WALK_INTO_FIRE](EVENT_POTENTIAL_WALK_INTO_FIRE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
