---
group: 0
kind: 264
id: "0xE4CBAC49"
---
## EVENT_SHOUT_TARGET_POSITION

| | |
|---|---|
| Id | `0xE4CBAC49` |
| Group | 0 |
| Kind (xboxsx-930) | 264 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOUT_TARGET_POSITION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 263 [EVENT_SHOUT_BLOCKING_LOS](EVENT_SHOUT_BLOCKING_LOS.md), kind 265 [EVENT_STATIC_COUNT_REACHED_MAX](EVENT_STATIC_COUNT_REACHED_MAX.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
