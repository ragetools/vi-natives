---
group: 0
kind: 280
id: "0x90F48BEB"
---
## EVENT_VEHICLE_CREATED

| | |
|---|---|
| Id | `0x90F48BEB` |
| Group | 0 |
| Kind (xboxsx-930) | 280 |
| Seen while the game ran | yes |
| Data size | 16 bytes |

The id is `joaat("EVENT_VEHICLE_CREATED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 279 [EVENT_PED_DESTROYED](EVENT_PED_DESTROYED.md), kind 281 [EVENT_VEHICLE_DESTROYED](EVENT_VEHICLE_DESTROYED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 16.
