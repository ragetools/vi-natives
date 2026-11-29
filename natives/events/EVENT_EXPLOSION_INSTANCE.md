---
group: 0
kind: 557
id: "0xE755A3E2"
---
## EVENT_EXPLOSION_INSTANCE

| | |
|---|---|
| Id | `0xE755A3E2` |
| Group | 0 |
| Kind (xboxsx-930) | 557 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_EXPLOSION_INSTANCE")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 556 [_0x8E931B1C](_0x8E931B1C.md), kind 558 [_0x12479D95](_0x12479D95.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
