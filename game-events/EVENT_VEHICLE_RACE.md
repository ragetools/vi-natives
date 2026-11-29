---
group: 0
kind: 585
id: "0x12C1232C"
---
## EVENT_VEHICLE_RACE

| | |
|---|---|
| Id | `0x12C1232C` |
| Group | 0 |
| Kind (xboxsx-930) | 585 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_VEHICLE_RACE")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 584 [_0x49294F3A](_0x49294F3A.md), kind 586 [_0xF3327D59](_0xF3327D59.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
