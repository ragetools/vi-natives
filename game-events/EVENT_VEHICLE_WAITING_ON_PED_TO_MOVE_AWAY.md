---
group: 0
kind: 83
id: "0xCA3065D3"
---
## EVENT_VEHICLE_WAITING_ON_PED_TO_MOVE_AWAY

| | |
|---|---|
| Id | `0xCA3065D3` |
| Group | 0 |
| Kind (xboxsx-930) | 83 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_WAITING_ON_PED_TO_MOVE_AWAY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 82 [_0xCB0F7744](_0xCB0F7744.md), kind 84 [EVENT_PED_COLLISION_WITH_PED](EVENT_PED_COLLISION_WITH_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
