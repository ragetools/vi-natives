---
group: 0
kind: 314
id: "0xCA9EF433"
---
## EVENT_PICKUP_SPAWNED

| | |
|---|---|
| Id | `0xCA9EF433` |
| Group | 0 |
| Kind (xboxsx-930) | 314 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PICKUP_SPAWNED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 313 [EVENT_HORSE_BROKEN](EVENT_HORSE_BROKEN.md), kind 315 [EVENT_DEBUG_SETUP_CUTSCENE_WORLD_STATE](EVENT_DEBUG_SETUP_CUTSCENE_WORLD_STATE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
