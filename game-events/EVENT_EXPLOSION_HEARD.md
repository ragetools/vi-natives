---
group: 0
kind: 40
id: "0xF7954F48"
---
## EVENT_EXPLOSION_HEARD

| | |
|---|---|
| Id | `0xF7954F48` |
| Group | 0 |
| Kind (xboxsx-930) | 40 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_EXPLOSION_HEARD")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 39 [EVENT_EXPLOSION](EVENT_EXPLOSION.md), kind 41 [EVENT_FIRE_NEARBY](EVENT_FIRE_NEARBY.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
