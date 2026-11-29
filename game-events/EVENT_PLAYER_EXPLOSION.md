---
group: 0
kind: 290
id: "0xFF6E7EC0"
---
## EVENT_PLAYER_EXPLOSION

| | |
|---|---|
| Id | `0xFF6E7EC0` |
| Group | 0 |
| Kind (xboxsx-930) | 290 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_EXPLOSION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 289 [EVENT_ENTITY_EXPLOSION](EVENT_ENTITY_EXPLOSION.md), kind 291 [_0x3337473C](_0x3337473C.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
