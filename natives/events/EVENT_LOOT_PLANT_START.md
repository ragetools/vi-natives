---
group: 0
kind: 298
id: "0x61C22F58"
---
## EVENT_LOOT_PLANT_START

| | |
|---|---|
| Id | `0x61C22F58` |
| Group | 0 |
| Kind (xboxsx-930) | 298 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LOOT_PLANT_START")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 297 [EVENT_LOOT_VALIDATION_FAIL](EVENT_LOOT_VALIDATION_FAIL.md), kind 299 [EVENT_MOUNT_REACTION](EVENT_MOUNT_REACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
