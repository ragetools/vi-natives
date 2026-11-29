---
group: 0
kind: 125
id: "0x0F513B99"
---
## EVENT_SCRIPT_COMMAND

| | |
|---|---|
| Id | `0x0F513B99` |
| Group | 0 |
| Kind (xboxsx-930) | 125 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SCRIPT_COMMAND")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 124 [EVENT_REVIVED](EVENT_REVIVED.md), kind 126 [EVENT_SHOCKING_AUDIBLE_REACTION](EVENT_SHOCKING_AUDIBLE_REACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
