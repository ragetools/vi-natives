---
group: 0
kind: 6
id: "0x6761671F"
---
## EVENT_ACQUAINTANCE_PED_DISGUISE

| | |
|---|---|
| Id | `0x6761671F` |
| Group | 0 |
| Kind (xboxsx-930) | 6 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_DISGUISE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 5 [EVENT_ACQUAINTANCE_PED_WANTED](EVENT_ACQUAINTANCE_PED_WANTED.md), kind 7 [EVENT_ACQUAINTANCE_PED_THIEF](EVENT_ACQUAINTANCE_PED_THIEF.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
