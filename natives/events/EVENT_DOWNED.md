---
group: 0
kind: 59
id: "0xAA6D2DC0"
---
## EVENT_DOWNED

| | |
|---|---|
| Id | `0xAA6D2DC0` |
| Group | 0 |
| Kind (xboxsx-930) | 59 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_DOWNED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 58 [EVENT_KNOCKEDOUT](EVENT_KNOCKEDOUT.md), kind 60 [EVENT_LASSO_DETACHED](EVENT_LASSO_DETACHED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
