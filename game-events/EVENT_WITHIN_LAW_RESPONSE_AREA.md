---
group: 0
kind: 283
id: "0xC6BC3DB5"
---
## EVENT_WITHIN_LAW_RESPONSE_AREA

| | |
|---|---|
| Id | `0xC6BC3DB5` |
| Group | 0 |
| Kind (xboxsx-930) | 283 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_WITHIN_LAW_RESPONSE_AREA")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 282 [EVENT_WITHIN_GUN_COMBAT_AREA](EVENT_WITHIN_GUN_COMBAT_AREA.md), kind 284 [EVENT_PLAYER_UNABLE_TO_ENTER_VEHICLE](EVENT_PLAYER_UNABLE_TO_ENTER_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
