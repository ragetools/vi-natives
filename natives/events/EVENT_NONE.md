---
group: 0
kind: 73
id: "0x122B9F0B"
---
## EVENT_NONE

| | |
|---|---|
| Id | `0x122B9F0B` |
| Group | 0 |
| Kind (xboxsx-930) | 73 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_NONE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 72 [EVENT_NEW_TASK](EVENT_NEW_TASK.md), kind 74 [EVENT_OBJECT_COLLISION](EVENT_OBJECT_COLLISION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
