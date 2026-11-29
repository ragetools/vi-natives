---
group: 0
kind: 518
id: "0xF4B1B438"
---
## EVENT_DISCOVERY_TRIGGERED

| | |
|---|---|
| Id | `0xF4B1B438` |
| Group | 0 |
| Kind (xboxsx-930) | 518 |
| Seen while the game ran | yes |
| Data size | 12 bytes |

The id is `joaat("EVENT_DISCOVERY_TRIGGERED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 517 [_0x63F18827](_0x63F18827.md), kind 519 [EVENT_LOCATION_DISCOVERED](EVENT_LOCATION_DISCOVERED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 12.
