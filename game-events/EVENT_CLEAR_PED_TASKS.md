---
group: 0
kind: 46
id: "0xE5D2FD49"
---
## EVENT_CLEAR_PED_TASKS

| | |
|---|---|
| Id | `0xE5D2FD49` |
| Group | 0 |
| Kind (xboxsx-930) | 46 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CLEAR_PED_TASKS")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 45 [EVENT_GIVE_PED_TASK](EVENT_GIVE_PED_TASK.md), kind 47 [EVENT_GUN_AIMED_AT](EVENT_GUN_AIMED_AT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
