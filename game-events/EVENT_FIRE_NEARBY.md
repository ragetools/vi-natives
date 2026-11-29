---
group: 0
kind: 41
id: "0x528A4C04"
---
## EVENT_FIRE_NEARBY

| | |
|---|---|
| Id | `0x528A4C04` |
| Group | 0 |
| Kind (xboxsx-930) | 41 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_FIRE_NEARBY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 40 [EVENT_EXPLOSION_HEARD](EVENT_EXPLOSION_HEARD.md), kind 42 [EVENT_FLUSH_TASKS](EVENT_FLUSH_TASKS.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
