---
group: 0
kind: 109
id: "0x50A7F350"
---
## EVENT_PLAYER_ON_ROOFTOP

| | |
|---|---|
| Id | `0x50A7F350` |
| Group | 0 |
| Kind (xboxsx-930) | 109 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_ON_ROOFTOP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 108 [EVENT_PLAYER_MOUNT_WILD_HORSE](EVENT_PLAYER_MOUNT_WILD_HORSE.md), kind 110 [EVENT_PLAYER_APPROACHED](EVENT_PLAYER_APPROACHED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
