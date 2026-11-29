---
group: 0
kind: 60
id: "0xA25B08DF"
---
## EVENT_LASSO_DETACHED

| | |
|---|---|
| Id | `0xA25B08DF` |
| Group | 0 |
| Kind (xboxsx-930) | 60 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LASSO_DETACHED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 59 [EVENT_DOWNED](EVENT_DOWNED.md), kind 61 [EVENT_LASSO_HIT](EVENT_LASSO_HIT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
