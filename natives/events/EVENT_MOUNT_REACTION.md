---
group: 0
kind: 299
id: "0xC649563F"
---
## EVENT_MOUNT_REACTION

| | |
|---|---|
| Id | `0xC649563F` |
| Group | 0 |
| Kind (xboxsx-930) | 299 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_MOUNT_REACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 298 [EVENT_LOOT_PLANT_START](EVENT_LOOT_PLANT_START.md), kind 300 [EVENT_SADDLE_TRANSFER](EVENT_SADDLE_TRANSFER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
