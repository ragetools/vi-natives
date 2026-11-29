---
group: 0
kind: 108
id: "0x9BB8CEB6"
---
## EVENT_PLAYER_MOUNT_WILD_HORSE

| | |
|---|---|
| Id | `0x9BB8CEB6` |
| Group | 0 |
| Kind (xboxsx-930) | 108 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_MOUNT_WILD_HORSE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 107 [EVENT_PLAYER_LOOK_FOCUS](EVENT_PLAYER_LOOK_FOCUS.md), kind 109 [EVENT_PLAYER_ON_ROOFTOP](EVENT_PLAYER_ON_ROOFTOP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
