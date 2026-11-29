---
group: 0
kind: 28
id: "0x0C3BCD61"
---
## EVENT_COMMUNICATE_EVENT

| | |
|---|---|
| Id | `0x0C3BCD61` |
| Group | 0 |
| Kind (xboxsx-930) | 28 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_COMMUNICATE_EVENT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 27 [EVENT_COMBAT_TAUNT](EVENT_COMBAT_TAUNT.md), kind 29 [EVENT_COP_CAR_BEING_STOLEN](EVENT_COP_CAR_BEING_STOLEN.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
