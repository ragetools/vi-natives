---
group: 0
kind: 124
id: "0x8368EC21"
---
## EVENT_REVIVED

| | |
|---|---|
| Id | `0x8368EC21` |
| Group | 0 |
| Kind (xboxsx-930) | 124 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_REVIVED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 123 [EVENT_REACTION_INVESTIGATE_THREAT](EVENT_REACTION_INVESTIGATE_THREAT.md), kind 125 [EVENT_SCRIPT_COMMAND](EVENT_SCRIPT_COMMAND.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
