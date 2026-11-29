---
group: 0
kind: 544
id: "0x8E57E7CE"
---
## EVENT_OBJECT_DROP

| | |
|---|---|
| Id | `0x8E57E7CE` |
| Group | 0 |
| Kind (xboxsx-930) | 544 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_OBJECT_DROP")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 543 [_0x26F239C7](_0x26F239C7.md), kind 545 [_0x1B5B1337](_0x1B5B1337.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
