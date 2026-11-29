---
group: 0
kind: 74
id: "0xC941871B"
---
## EVENT_OBJECT_COLLISION

| | |
|---|---|
| Id | `0xC941871B` |
| Group | 0 |
| Kind (xboxsx-930) | 74 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_OBJECT_COLLISION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 73 [EVENT_NONE](EVENT_NONE.md), kind 75 [EVENT_ON_FIRE](EVENT_ON_FIRE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
