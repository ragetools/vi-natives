---
group: 0
kind: 399
id: "0x17C8F047"
---
## EVENT_JURISDICTION_CHANGED

| | |
|---|---|
| Id | `0x17C8F047` |
| Group | 0 |
| Kind (xboxsx-930) | 399 |
| Seen while the game ran | yes |
| Data size | 24 bytes |

The id is `joaat("EVENT_JURISDICTION_CHANGED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 398 [_0x5CC05A62](_0x5CC05A62.md), kind 400 [_0x52429FB2](_0x52429FB2.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 24.
