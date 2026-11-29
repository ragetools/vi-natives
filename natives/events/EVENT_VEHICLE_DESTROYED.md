---
group: 0
kind: 281
id: "0xB69B22C7"
---
## EVENT_VEHICLE_DESTROYED

| | |
|---|---|
| Id | `0xB69B22C7` |
| Group | 0 |
| Kind (xboxsx-930) | 281 |
| Seen while the game ran | yes |
| Data size | 16 bytes |

The id is `joaat("EVENT_VEHICLE_DESTROYED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 280 [EVENT_VEHICLE_CREATED](EVENT_VEHICLE_CREATED.md), kind 282 [EVENT_WITHIN_GUN_COMBAT_AREA](EVENT_WITHIN_GUN_COMBAT_AREA.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 16.
