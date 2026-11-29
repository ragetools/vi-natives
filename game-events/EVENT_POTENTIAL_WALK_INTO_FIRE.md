---
group: 0
kind: 116
id: "0xC619BE76"
---
## EVENT_POTENTIAL_WALK_INTO_FIRE

| | |
|---|---|
| Id | `0xC619BE76` |
| Group | 0 |
| Kind (xboxsx-930) | 116 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_POTENTIAL_WALK_INTO_FIRE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 115 [EVENT_POTENTIAL_GET_RUN_OVER](EVENT_POTENTIAL_GET_RUN_OVER.md), kind 117 [EVENT_POTENTIAL_WALK_INTO_OBJECT](EVENT_POTENTIAL_WALK_INTO_OBJECT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
