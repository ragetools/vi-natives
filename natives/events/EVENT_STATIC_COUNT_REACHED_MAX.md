---
group: 0
kind: 265
id: "0xD32F6C76"
---
## EVENT_STATIC_COUNT_REACHED_MAX

| | |
|---|---|
| Id | `0xD32F6C76` |
| Group | 0 |
| Kind (xboxsx-930) | 265 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_STATIC_COUNT_REACHED_MAX")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 264 [EVENT_SHOUT_TARGET_POSITION](EVENT_SHOUT_TARGET_POSITION.md), kind 266 [EVENT_STUCK_IN_AIR](EVENT_STUCK_IN_AIR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
