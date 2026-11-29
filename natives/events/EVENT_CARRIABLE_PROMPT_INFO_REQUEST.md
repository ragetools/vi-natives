---
group: 0
kind: 322
id: "0xDD49DDE5"
---
## EVENT_CARRIABLE_PROMPT_INFO_REQUEST

| | |
|---|---|
| Id | `0xDD49DDE5` |
| Group | 0 |
| Kind (xboxsx-930) | 322 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CARRIABLE_PROMPT_INFO_REQUEST")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 321 [EVENT_ITEM_PROMPT_INFO_REQUEST](EVENT_ITEM_PROMPT_INFO_REQUEST.md), kind 323 [EVENT_HEARD_DEAD_PED_COLLISION](EVENT_HEARD_DEAD_PED_COLLISION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
