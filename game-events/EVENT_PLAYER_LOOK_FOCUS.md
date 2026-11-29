---
group: 0
kind: 107
id: "0x461B885F"
---
## EVENT_PLAYER_LOOK_FOCUS

| | |
|---|---|
| Id | `0x461B885F` |
| Group | 0 |
| Kind (xboxsx-930) | 107 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_LOOK_FOCUS")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 106 [_0xFEE4159D](_0xFEE4159D.md), kind 108 [EVENT_PLAYER_MOUNT_WILD_HORSE](EVENT_PLAYER_MOUNT_WILD_HORSE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
