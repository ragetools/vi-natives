---
group: 0
kind: 519
id: "0x145B0AE4"
---
## EVENT_LOCATION_DISCOVERED

| | |
|---|---|
| Id | `0x145B0AE4` |
| Group | 0 |
| Kind (xboxsx-930) | 519 |
| Seen while the game ran | yes |
| Data size | 24 bytes |

The id is `joaat("EVENT_LOCATION_DISCOVERED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 518 [EVENT_DISCOVERY_TRIGGERED](EVENT_DISCOVERY_TRIGGERED.md), kind 520 [EVENT_VEHICLE_RACING](EVENT_VEHICLE_RACING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 24.
