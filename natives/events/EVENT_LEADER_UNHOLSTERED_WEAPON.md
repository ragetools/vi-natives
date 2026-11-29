---
group: 0
kind: 68
id: "0xE3B83A2C"
---
## EVENT_LEADER_UNHOLSTERED_WEAPON

| | |
|---|---|
| Id | `0xE3B83A2C` |
| Group | 0 |
| Kind (xboxsx-930) | 68 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LEADER_UNHOLSTERED_WEAPON")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 67 [EVENT_LEADER_LEFT_COVER](EVENT_LEADER_LEFT_COVER.md), kind 69 [EVENT_MELEE_ACTION](EVENT_MELEE_ACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
