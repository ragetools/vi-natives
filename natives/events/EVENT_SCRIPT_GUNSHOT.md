---
group: 0
kind: 506
id: "0x839F30DC"
---
## EVENT_SCRIPT_GUNSHOT

| | |
|---|---|
| Id | `0x839F30DC` |
| Group | 0 |
| Kind (xboxsx-930) | 506 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SCRIPT_GUNSHOT")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 505 [_0x4DA0D788](_0x4DA0D788.md), kind 507 [EVENT_VEHICLE_STUCK](EVENT_VEHICLE_STUCK.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
