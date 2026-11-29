---
group: 0
kind: 520
id: "0x765E031E"
---
## EVENT_VEHICLE_RACING

| | |
|---|---|
| Id | `0x765E031E` |
| Group | 0 |
| Kind (xboxsx-930) | 520 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_RACING")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 519 [EVENT_LOCATION_DISCOVERED](EVENT_LOCATION_DISCOVERED.md), kind 521 [_0x2749BC4F](_0x2749BC4F.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
