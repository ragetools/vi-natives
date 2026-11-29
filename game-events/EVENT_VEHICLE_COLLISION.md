---
group: 0
kind: 270
id: "0x3F844EF0"
---
## EVENT_VEHICLE_COLLISION

| | |
|---|---|
| Id | `0x3F844EF0` |
| Group | 0 |
| Kind (xboxsx-930) | 270 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_COLLISION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 269 [EVENT_UNIDENTIFIED_PED](EVENT_UNIDENTIFIED_PED.md), kind 271 [EVENT_VEHICLE_DAMAGE_WEAPON](EVENT_VEHICLE_DAMAGE_WEAPON.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
