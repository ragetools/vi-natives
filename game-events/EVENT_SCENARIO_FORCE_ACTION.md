---
group: 0
kind: 285
id: "0x7947C4E9"
---
## EVENT_SCENARIO_FORCE_ACTION

| | |
|---|---|
| Id | `0x7947C4E9` |
| Group | 0 |
| Kind (xboxsx-930) | 285 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SCENARIO_FORCE_ACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 284 [EVENT_PLAYER_UNABLE_TO_ENTER_VEHICLE](EVENT_PLAYER_UNABLE_TO_ENTER_VEHICLE.md), kind 286 [EVENT_STAT_VALUE_CHANGED](EVENT_STAT_VALUE_CHANGED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
