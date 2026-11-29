---
group: 0
kind: 297
id: "0xA608435E"
---
## EVENT_LOOT_VALIDATION_FAIL

| | |
|---|---|
| Id | `0xA608435E` |
| Group | 0 |
| Kind (xboxsx-930) | 297 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LOOT_VALIDATION_FAIL")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 296 [EVENT_LOOT](EVENT_LOOT.md), kind 298 [EVENT_LOOT_PLANT_START](EVENT_LOOT_PLANT_START.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
