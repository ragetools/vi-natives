---
group: 0
kind: 360
id: "0x15DF19C7"
---
## EVENT_HOSTAGE_REGISTRATION

| | |
|---|---|
| Id | `0x15DF19C7` |
| Group | 0 |
| Kind (xboxsx-930) | 360 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HOSTAGE_REGISTRATION")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 359 [EVENT_OBJECTIVE_FINISHED](EVENT_OBJECTIVE_FINISHED.md), kind 361 [_0x2E34B472](_0x2E34B472.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
