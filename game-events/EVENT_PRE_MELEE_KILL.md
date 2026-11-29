---
group: 0
kind: 325
id: "0x3114B476"
---
## EVENT_PRE_MELEE_KILL

| | |
|---|---|
| Id | `0x3114B476` |
| Group | 0 |
| Kind (xboxsx-930) | 325 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PRE_MELEE_KILL")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 324 [EVENT_RECOVER_AFTER_KNOCKOUT](EVENT_RECOVER_AFTER_KNOCKOUT.md), kind 326 [EVENT_SEEN_TERRIFIED_PED](EVENT_SEEN_TERRIFIED_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
