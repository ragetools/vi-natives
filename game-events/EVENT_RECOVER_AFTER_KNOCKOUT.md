---
group: 0
kind: 324
id: "0xD93DDEDA"
---
## EVENT_RECOVER_AFTER_KNOCKOUT

| | |
|---|---|
| Id | `0xD93DDEDA` |
| Group | 0 |
| Kind (xboxsx-930) | 324 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_RECOVER_AFTER_KNOCKOUT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 323 [EVENT_HEARD_DEAD_PED_COLLISION](EVENT_HEARD_DEAD_PED_COLLISION.md), kind 325 [EVENT_PRE_MELEE_KILL](EVENT_PRE_MELEE_KILL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
