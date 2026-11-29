---
group: 0
kind: 296
id: "0xA5E4EAF7"
---
## EVENT_LOOT

| | |
|---|---|
| Id | `0xA5E4EAF7` |
| Group | 0 |
| Kind (xboxsx-930) | 296 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LOOT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 295 [EVENT_GET_UP](EVENT_GET_UP.md), kind 297 [EVENT_LOOT_VALIDATION_FAIL](EVENT_LOOT_VALIDATION_FAIL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
