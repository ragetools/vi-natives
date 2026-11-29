---
group: 0
kind: 126
id: "0xEC6681EB"
---
## EVENT_SHOCKING_AUDIBLE_REACTION

| | |
|---|---|
| Id | `0xEC6681EB` |
| Group | 0 |
| Kind (xboxsx-930) | 126 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_AUDIBLE_REACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 125 [EVENT_SCRIPT_COMMAND](EVENT_SCRIPT_COMMAND.md), kind 127 [EVENT_SHOCKING_BEAT_ALARMING](EVENT_SHOCKING_BEAT_ALARMING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
