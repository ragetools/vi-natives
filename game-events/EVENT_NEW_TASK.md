---
group: 0
kind: 72
id: "0x3C92FE30"
---
## EVENT_NEW_TASK

| | |
|---|---|
| Id | `0x3C92FE30` |
| Group | 0 |
| Kind (xboxsx-930) | 72 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_NEW_TASK")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 71 [EVENT_MUST_LEAVE_BOAT](EVENT_MUST_LEAVE_BOAT.md), kind 73 [EVENT_NONE](EVENT_NONE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
