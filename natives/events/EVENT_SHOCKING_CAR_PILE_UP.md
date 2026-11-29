---
group: 0
kind: 144
id: "0xAD762E84"
---
## EVENT_SHOCKING_CAR_PILE_UP

| | |
|---|---|
| Id | `0xAD762E84` |
| Group | 0 |
| Kind (xboxsx-930) | 144 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_CAR_PILE_UP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 143 [EVENT_SHOCKING_BREACH_ATTEMPT](EVENT_SHOCKING_BREACH_ATTEMPT.md), kind 145 [EVENT_SHOCKING_CAR_ON_CAR](EVENT_SHOCKING_CAR_ON_CAR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
