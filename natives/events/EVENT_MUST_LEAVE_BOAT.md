---
group: 0
kind: 71
id: "0x1EF1314F"
---
## EVENT_MUST_LEAVE_BOAT

| | |
|---|---|
| Id | `0x1EF1314F` |
| Group | 0 |
| Kind (xboxsx-930) | 71 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_MUST_LEAVE_BOAT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 70 [EVENT_MOUNTED_COLLISION](EVENT_MOUNTED_COLLISION.md), kind 72 [EVENT_NEW_TASK](EVENT_NEW_TASK.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
