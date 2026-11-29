---
group: 0
kind: 29
id: "0x5C49FE85"
---
## EVENT_COP_CAR_BEING_STOLEN

| | |
|---|---|
| Id | `0x5C49FE85` |
| Group | 0 |
| Kind (xboxsx-930) | 29 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_COP_CAR_BEING_STOLEN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 28 [EVENT_COMMUNICATE_EVENT](EVENT_COMMUNICATE_EVENT.md), kind 30 [EVENT_CRIME_CONFIRMED](EVENT_CRIME_CONFIRMED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
