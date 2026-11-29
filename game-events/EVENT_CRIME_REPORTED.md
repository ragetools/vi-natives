---
group: 0
kind: 31
id: "0xCE863CA3"
---
## EVENT_CRIME_REPORTED

| | |
|---|---|
| Id | `0xCE863CA3` |
| Group | 0 |
| Kind (xboxsx-930) | 31 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CRIME_REPORTED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 30 [EVENT_CRIME_CONFIRMED](EVENT_CRIME_CONFIRMED.md), kind 32 [EVENT_DAMAGE](EVENT_DAMAGE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
