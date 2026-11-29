---
group: 0
kind: 61
id: "0xDC649C5F"
---
## EVENT_LASSO_HIT

| | |
|---|---|
| Id | `0xDC649C5F` |
| Group | 0 |
| Kind (xboxsx-930) | 61 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LASSO_HIT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 60 [EVENT_LASSO_DETACHED](EVENT_LASSO_DETACHED.md), kind 62 [EVENT_BOLAS_HIT](EVENT_BOLAS_HIT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
