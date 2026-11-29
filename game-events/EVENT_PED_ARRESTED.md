---
group: 0
kind: 423
id: "0xC57CC72D"
---
## EVENT_PED_ARRESTED

| | |
|---|---|
| Id | `0xC57CC72D` |
| Group | 0 |
| Kind (xboxsx-930) | 423 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_ARRESTED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 422 [_0x38D5C031](_0x38D5C031.md), kind 424 [_0x2008C319](_0x2008C319.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
