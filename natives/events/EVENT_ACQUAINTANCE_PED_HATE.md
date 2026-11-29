---
group: 0
kind: 2
id: "0x19FBE63B"
---
## EVENT_ACQUAINTANCE_PED_HATE

| | |
|---|---|
| Id | `0x19FBE63B` |
| Group | 0 |
| Kind (xboxsx-930) | 2 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_HATE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 1 [EVENT_ACQUAINTANCE_PED_DISLIKE](EVENT_ACQUAINTANCE_PED_DISLIKE.md), kind 3 [EVENT_ACQUAINTANCE_PED_LIKE](EVENT_ACQUAINTANCE_PED_LIKE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
