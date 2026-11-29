---
group: 0
kind: 531
id: "0x63C22FA4"
---
## EVENT_INVESTIGATION_PROGRESS

| | |
|---|---|
| Id | `0x63C22FA4` |
| Group | 0 |
| Kind (xboxsx-930) | 531 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INVESTIGATION_PROGRESS")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 530 [_0xA42899F1](_0xA42899F1.md), kind 532 [_0xEAFAB2A7](_0xEAFAB2A7.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
