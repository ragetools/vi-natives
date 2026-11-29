---
group: 0
kind: 284
id: "0xBB10C8A0"
---
## EVENT_PLAYER_UNABLE_TO_ENTER_VEHICLE

| | |
|---|---|
| Id | `0xBB10C8A0` |
| Group | 0 |
| Kind (xboxsx-930) | 284 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_UNABLE_TO_ENTER_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 283 [EVENT_WITHIN_LAW_RESPONSE_AREA](EVENT_WITHIN_LAW_RESPONSE_AREA.md), kind 285 [EVENT_SCENARIO_FORCE_ACTION](EVENT_SCENARIO_FORCE_ACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
