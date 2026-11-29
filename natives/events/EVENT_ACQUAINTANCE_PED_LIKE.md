---
group: 0
kind: 3
id: "0x95FCABC8"
---
## EVENT_ACQUAINTANCE_PED_LIKE

| | |
|---|---|
| Id | `0x95FCABC8` |
| Group | 0 |
| Kind (xboxsx-930) | 3 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_LIKE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 2 [EVENT_ACQUAINTANCE_PED_HATE](EVENT_ACQUAINTANCE_PED_HATE.md), kind 4 [EVENT_ACQUAINTANCE_PED_RESPECT](EVENT_ACQUAINTANCE_PED_RESPECT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
