---
group: 0
kind: 412
id: "0x6C7DC087"
---
## EVENT_ELEVATOR_CALLED

| | |
|---|---|
| Id | `0x6C7DC087` |
| Group | 0 |
| Kind (xboxsx-930) | 412 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ELEVATOR_CALLED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 411 [_0xA1DA51BC](_0xA1DA51BC.md), kind 413 [_0x9CD18948](_0x9CD18948.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
