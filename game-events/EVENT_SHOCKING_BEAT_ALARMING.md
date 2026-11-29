---
group: 0
kind: 127
id: "0x595145C4"
---
## EVENT_SHOCKING_BEAT_ALARMING

| | |
|---|---|
| Id | `0x595145C4` |
| Group | 0 |
| Kind (xboxsx-930) | 127 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_BEAT_ALARMING")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 126 [EVENT_SHOCKING_AUDIBLE_REACTION](EVENT_SHOCKING_AUDIBLE_REACTION.md), kind 128 [EVENT_SHOCKING_BEAT_AMUSING](EVENT_SHOCKING_BEAT_AMUSING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
