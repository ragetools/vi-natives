---
group: 0
kind: 84
id: "0x8E8CAFE1"
---
## EVENT_PED_COLLISION_WITH_PED

| | |
|---|---|
| Id | `0x8E8CAFE1` |
| Group | 0 |
| Kind (xboxsx-930) | 84 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_COLLISION_WITH_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 83 [EVENT_VEHICLE_WAITING_ON_PED_TO_MOVE_AWAY](EVENT_VEHICLE_WAITING_ON_PED_TO_MOVE_AWAY.md), kind 85 [EVENT_PED_COLLISION_WITH_PLAYER](EVENT_PED_COLLISION_WITH_PLAYER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
