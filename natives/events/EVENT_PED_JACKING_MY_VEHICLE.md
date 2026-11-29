---
group: 0
kind: 87
id: "0x8F2C7B5D"
---
## EVENT_PED_JACKING_MY_VEHICLE

| | |
|---|---|
| Id | `0x8F2C7B5D` |
| Group | 0 |
| Kind (xboxsx-930) | 87 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_JACKING_MY_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 86 [EVENT_PED_ENTERED_MY_VEHICLE](EVENT_PED_ENTERED_MY_VEHICLE.md), kind 88 [EVENT_PED_ON_VEHICLE_ROOF](EVENT_PED_ON_VEHICLE_ROOF.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
