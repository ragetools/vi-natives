---
group: 0
kind: 474
id: "0xEFE76D6C"
---
## EVENT_IDX_PROFILE

| | |
|---|---|
| Id | `0xEFE76D6C` |
| Group | 0 |
| Kind (xboxsx-930) | 474 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_IDX_PROFILE")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 473 [_0xA5B05406](_0xA5B05406.md), kind 475 [_0x03DFFBCB](_0x03DFFBCB.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
