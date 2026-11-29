---
group: 0
kind: 453
id: "0xA06AA928"
---
## EVENT_WANTED_DISABLED

| | |
|---|---|
| Id | `0xA06AA928` |
| Group | 0 |
| Kind (xboxsx-930) | 453 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_WANTED_DISABLED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 452 [_0x54B1F427](_0x54B1F427.md), kind 454 [_0x55EC33AB](_0x55EC33AB.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
