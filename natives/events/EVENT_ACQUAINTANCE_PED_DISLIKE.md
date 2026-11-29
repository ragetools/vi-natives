---
group: 0
kind: 1
id: "0x89F02B9A"
---
## EVENT_ACQUAINTANCE_PED_DISLIKE

| | |
|---|---|
| Id | `0x89F02B9A` |
| Group | 0 |
| Kind (xboxsx-930) | 1 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_DISLIKE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 0 [EVENT_AI_INVALID](EVENT_AI_INVALID.md), kind 2 [EVENT_ACQUAINTANCE_PED_HATE](EVENT_ACQUAINTANCE_PED_HATE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
