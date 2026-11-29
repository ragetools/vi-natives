---
group: 0
kind: 279
id: "0x60F35A24"
---
## EVENT_PED_DESTROYED

| | |
|---|---|
| Id | `0x60F35A24` |
| Group | 0 |
| Kind (xboxsx-930) | 279 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_DESTROYED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 278 [EVENT_PED_CREATED](EVENT_PED_CREATED.md), kind 280 [EVENT_VEHICLE_CREATED](EVENT_VEHICLE_CREATED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
