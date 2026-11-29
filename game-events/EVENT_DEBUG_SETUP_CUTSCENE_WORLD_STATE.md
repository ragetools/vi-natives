---
group: 0
kind: 315
id: "0x8C8C49F3"
---
## EVENT_DEBUG_SETUP_CUTSCENE_WORLD_STATE

| | |
|---|---|
| Id | `0x8C8C49F3` |
| Group | 0 |
| Kind (xboxsx-930) | 315 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_DEBUG_SETUP_CUTSCENE_WORLD_STATE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 314 [EVENT_PICKUP_SPAWNED](EVENT_PICKUP_SPAWNED.md), kind 316 [EVENT_WAIT_FOR_INTERACTION](EVENT_WAIT_FOR_INTERACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
