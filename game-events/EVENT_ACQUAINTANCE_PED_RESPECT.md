---
group: 0
kind: 4
id: "0xE7BDBBA5"
---
## EVENT_ACQUAINTANCE_PED_RESPECT

| | |
|---|---|
| Id | `0xE7BDBBA5` |
| Group | 0 |
| Kind (xboxsx-930) | 4 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_RESPECT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 3 [EVENT_ACQUAINTANCE_PED_LIKE](EVENT_ACQUAINTANCE_PED_LIKE.md), kind 5 [EVENT_ACQUAINTANCE_PED_WANTED](EVENT_ACQUAINTANCE_PED_WANTED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
