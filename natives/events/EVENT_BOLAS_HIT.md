---
group: 0
kind: 62
id: "0x2286D516"
---
## EVENT_BOLAS_HIT

| | |
|---|---|
| Id | `0x2286D516` |
| Group | 0 |
| Kind (xboxsx-930) | 62 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_BOLAS_HIT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 61 [EVENT_LASSO_HIT](EVENT_LASSO_HIT.md), kind 63 [EVENT_LEADER_ENTERED_CAR_AS_DRIVER](EVENT_LEADER_ENTERED_CAR_AS_DRIVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
