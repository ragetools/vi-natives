---
group: 0
kind: 5
id: "0x1E739F07"
---
## EVENT_ACQUAINTANCE_PED_WANTED

| | |
|---|---|
| Id | `0x1E739F07` |
| Group | 0 |
| Kind (xboxsx-930) | 5 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ACQUAINTANCE_PED_WANTED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 4 [EVENT_ACQUAINTANCE_PED_RESPECT](EVENT_ACQUAINTANCE_PED_RESPECT.md), kind 6 [EVENT_ACQUAINTANCE_PED_DISGUISE](EVENT_ACQUAINTANCE_PED_DISGUISE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
