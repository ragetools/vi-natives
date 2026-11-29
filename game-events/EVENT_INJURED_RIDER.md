---
group: 0
kind: 52
id: "0xF00A0D83"
---
## EVENT_INJURED_RIDER

| | |
|---|---|
| Id | `0xF00A0D83` |
| Group | 0 |
| Kind (xboxsx-930) | 52 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INJURED_RIDER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 51 [EVENT_INJURED_CRY_FOR_HELP](EVENT_INJURED_CRY_FOR_HELP.md), kind 53 [EVENT_INJURED_DRIVER](EVENT_INJURED_DRIVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
