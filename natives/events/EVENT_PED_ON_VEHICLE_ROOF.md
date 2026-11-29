---
group: 0
kind: 88
id: "0x10767997"
---
## EVENT_PED_ON_VEHICLE_ROOF

| | |
|---|---|
| Id | `0x10767997` |
| Group | 0 |
| Kind (xboxsx-930) | 88 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_ON_VEHICLE_ROOF")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 87 [EVENT_PED_JACKING_MY_VEHICLE](EVENT_PED_JACKING_MY_VEHICLE.md), kind 89 [EVENT_PERSCHAR_PED_SPAWNED](EVENT_PERSCHAR_PED_SPAWNED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
