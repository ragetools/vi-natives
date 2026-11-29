---
group: 0
kind: 45
id: "0x74312E71"
---
## EVENT_GIVE_PED_TASK

| | |
|---|---|
| Id | `0x74312E71` |
| Group | 0 |
| Kind (xboxsx-930) | 45 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_GIVE_PED_TASK")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 44 [EVENT_GET_OUT_OF_WATER](EVENT_GET_OUT_OF_WATER.md), kind 46 [EVENT_CLEAR_PED_TASKS](EVENT_CLEAR_PED_TASKS.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
