---
group: 0
kind: 128
id: "0xF5438B5B"
---
## EVENT_SHOCKING_BEAT_AMUSING

| | |
|---|---|
| Id | `0xF5438B5B` |
| Group | 0 |
| Kind (xboxsx-930) | 128 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_BEAT_AMUSING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 127 [EVENT_SHOCKING_BEAT_ALARMING](EVENT_SHOCKING_BEAT_ALARMING.md), kind 129 [EVENT_SHOCKING_BEAT_DANGEROUS](EVENT_SHOCKING_BEAT_DANGEROUS.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
