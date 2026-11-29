---
group: 0
kind: 114
id: "0x26C4368E"
---
## EVENT_POTENTIAL_BLAST

| | |
|---|---|
| Id | `0x26C4368E` |
| Group | 0 |
| Kind (xboxsx-930) | 114 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_BLAST")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 113 [EVENT_POTENTIAL_BE_WALKED_INTO](EVENT_POTENTIAL_BE_WALKED_INTO.md), kind 115 [EVENT_POTENTIAL_GET_RUN_OVER](EVENT_POTENTIAL_GET_RUN_OVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
