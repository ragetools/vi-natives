---
group: 0
kind: 30
id: "0x72B20426"
---
## EVENT_CRIME_CONFIRMED

| | |
|---|---|
| Id | `0x72B20426` |
| Group | 0 |
| Kind (xboxsx-930) | 30 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CRIME_CONFIRMED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 29 [EVENT_COP_CAR_BEING_STOLEN](EVENT_COP_CAR_BEING_STOLEN.md), kind 31 [EVENT_CRIME_REPORTED](EVENT_CRIME_REPORTED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
