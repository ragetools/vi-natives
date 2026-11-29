---
group: 0
kind: 32
id: "0xC5AC88F7"
---
## EVENT_DAMAGE

| | |
|---|---|
| Id | `0xC5AC88F7` |
| Group | 0 |
| Kind (xboxsx-930) | 32 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_DAMAGE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 31 [EVENT_CRIME_REPORTED](EVENT_CRIME_REPORTED.md), kind 33 [EVENT_DEATH](EVENT_DEATH.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
