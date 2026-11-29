---
group: 0
kind: 129
id: "0x1E9F2A26"
---
## EVENT_SHOCKING_BEAT_DANGEROUS

| | |
|---|---|
| Id | `0x1E9F2A26` |
| Group | 0 |
| Kind (xboxsx-930) | 129 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_BEAT_DANGEROUS")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 128 [EVENT_SHOCKING_BEAT_AMUSING](EVENT_SHOCKING_BEAT_AMUSING.md), kind 130 [EVENT_SHOCKING_DISTURBANCE](EVENT_SHOCKING_DISTURBANCE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
