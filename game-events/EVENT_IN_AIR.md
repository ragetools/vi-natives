---
group: 0
kind: 56
id: "0x33F4E093"
---
## EVENT_IN_AIR

| | |
|---|---|
| Id | `0x33F4E093` |
| Group | 0 |
| Kind (xboxsx-930) | 56 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_IN_AIR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 55 [EVENT_CRIME_CRY_FOR_HELP](EVENT_CRIME_CRY_FOR_HELP.md), kind 57 [EVENT_IN_WATER](EVENT_IN_WATER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
