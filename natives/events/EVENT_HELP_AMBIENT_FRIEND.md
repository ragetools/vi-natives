---
group: 0
kind: 49
id: "0xEFFF65EE"
---
## EVENT_HELP_AMBIENT_FRIEND

| | |
|---|---|
| Id | `0xEFFF65EE` |
| Group | 0 |
| Kind (xboxsx-930) | 49 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HELP_AMBIENT_FRIEND")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 48 [EVENT_HEADSHOT_BLOCKED_BY_HAT](EVENT_HEADSHOT_BLOCKED_BY_HAT.md), kind 50 [EVENT_HOGTIED_ENTITY_PICKED_UP](EVENT_HOGTIED_ENTITY_PICKED_UP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
