---
group: 0
kind: 54
id: "0x1478EFD3"
---
## EVENT_INJURED_OWNER

| | |
|---|---|
| Id | `0x1478EFD3` |
| Group | 0 |
| Kind (xboxsx-930) | 54 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INJURED_OWNER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 53 [EVENT_INJURED_DRIVER](EVENT_INJURED_DRIVER.md), kind 55 [EVENT_CRIME_CRY_FOR_HELP](EVENT_CRIME_CRY_FOR_HELP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
