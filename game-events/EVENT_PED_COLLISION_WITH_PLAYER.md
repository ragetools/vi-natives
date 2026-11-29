---
group: 0
kind: 85
id: "0xAB4087DA"
---
## EVENT_PED_COLLISION_WITH_PLAYER

| | |
|---|---|
| Id | `0xAB4087DA` |
| Group | 0 |
| Kind (xboxsx-930) | 85 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_COLLISION_WITH_PLAYER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 84 [EVENT_PED_COLLISION_WITH_PED](EVENT_PED_COLLISION_WITH_PED.md), kind 86 [EVENT_PED_ENTERED_MY_VEHICLE](EVENT_PED_ENTERED_MY_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
