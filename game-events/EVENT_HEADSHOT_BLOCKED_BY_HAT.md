---
group: 0
kind: 48
id: "0x4578A51D"
---
## EVENT_HEADSHOT_BLOCKED_BY_HAT

| | |
|---|---|
| Id | `0x4578A51D` |
| Group | 0 |
| Kind (xboxsx-930) | 48 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HEADSHOT_BLOCKED_BY_HAT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 47 [EVENT_GUN_AIMED_AT](EVENT_GUN_AIMED_AT.md), kind 49 [EVENT_HELP_AMBIENT_FRIEND](EVENT_HELP_AMBIENT_FRIEND.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
