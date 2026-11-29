---
group: 0
kind: 7
id: "0x7A39BCD6"
---
## EVENT_ACQUAINTANCE_PED_THIEF

| | |
|---|---|
| Id | `0x7A39BCD6` |
| Group | 0 |
| Kind (xboxsx-930) | 7 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_THIEF")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 6 [EVENT_ACQUAINTANCE_PED_DISGUISE](EVENT_ACQUAINTANCE_PED_DISGUISE.md), kind 8 [EVENT_AMBIENT_CONTENT](EVENT_AMBIENT_CONTENT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
