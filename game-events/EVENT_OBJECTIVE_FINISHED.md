---
group: 0
kind: 359
id: "0xF7AE048D"
---
## EVENT_OBJECTIVE_FINISHED

| | |
|---|---|
| Id | `0xF7AE048D` |
| Group | 0 |
| Kind (xboxsx-930) | 359 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_OBJECTIVE_FINISHED")`: the name was matched as `EVENT_` plus two words; a few such matches may be coincidences.

Neighbours in the engine table: kind 358 [_0xF9B1C54F](_0xF9B1C54F.md), kind 360 [EVENT_HOSTAGE_REGISTRATION](EVENT_HOSTAGE_REGISTRATION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
