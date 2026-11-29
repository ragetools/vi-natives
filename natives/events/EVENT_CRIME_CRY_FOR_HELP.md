---
group: 0
kind: 55
id: "0xA6A917B2"
---
## EVENT_CRIME_CRY_FOR_HELP

| | |
|---|---|
| Id | `0xA6A917B2` |
| Group | 0 |
| Kind (xboxsx-930) | 55 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CRIME_CRY_FOR_HELP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 54 [EVENT_INJURED_OWNER](EVENT_INJURED_OWNER.md), kind 56 [EVENT_IN_AIR](EVENT_IN_AIR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
