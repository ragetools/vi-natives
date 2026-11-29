---
group: 0
kind: 39
id: "0x759AE323"
---
## EVENT_EXPLOSION

| | |
|---|---|
| Id | `0x759AE323` |
| Group | 0 |
| Kind (xboxsx-930) | 39 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_EXPLOSION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 38 [EVENT_ENTITY_HOGTIED](EVENT_ENTITY_HOGTIED.md), kind 40 [EVENT_EXPLOSION_HEARD](EVENT_EXPLOSION_HEARD.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
