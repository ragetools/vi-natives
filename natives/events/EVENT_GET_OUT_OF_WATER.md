---
group: 0
kind: 44
id: "0x5D9A0C92"
---
## EVENT_GET_OUT_OF_WATER

| | |
|---|---|
| Id | `0x5D9A0C92` |
| Group | 0 |
| Kind (xboxsx-930) | 44 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_GET_OUT_OF_WATER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 43 [_0x52E32D93](_0x52E32D93.md), kind 45 [EVENT_GIVE_PED_TASK](EVENT_GIVE_PED_TASK.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
