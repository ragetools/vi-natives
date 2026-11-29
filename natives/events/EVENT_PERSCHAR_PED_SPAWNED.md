---
group: 0
kind: 89
id: "0xA44CD273"
---
## EVENT_PERSCHAR_PED_SPAWNED

| | |
|---|---|
| Id | `0xA44CD273` |
| Group | 0 |
| Kind (xboxsx-930) | 89 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PERSCHAR_PED_SPAWNED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 88 [EVENT_PED_ON_VEHICLE_ROOF](EVENT_PED_ON_VEHICLE_ROOF.md), kind 90 [EVENT_PICKUP_CARRIABLE](EVENT_PICKUP_CARRIABLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
