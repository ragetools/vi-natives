---
group: 0
kind: 323
id: "0x19C1F20F"
---
## EVENT_HEARD_DEAD_PED_COLLISION

| | |
|---|---|
| Id | `0x19C1F20F` |
| Group | 0 |
| Kind (xboxsx-930) | 323 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HEARD_DEAD_PED_COLLISION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 322 [EVENT_CARRIABLE_PROMPT_INFO_REQUEST](EVENT_CARRIABLE_PROMPT_INFO_REQUEST.md), kind 324 [EVENT_RECOVER_AFTER_KNOCKOUT](EVENT_RECOVER_AFTER_KNOCKOUT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
