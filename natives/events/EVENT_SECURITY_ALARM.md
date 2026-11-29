---
group: 0
kind: 591
id: "0x05B8BD49"
---
## EVENT_SECURITY_ALARM

| | |
|---|---|
| Id | `0x05B8BD49` |
| Group | 0 |
| Kind (xboxsx-930) | 591 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SECURITY_ALARM")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 590 [_0xB8630819](_0xB8630819.md), kind 592 [_0x3ECC00E6](_0x3ECC00E6.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
