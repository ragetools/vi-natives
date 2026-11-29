---
group: 0
kind: 289
id: "0xF79F5B8B"
---
## EVENT_ENTITY_EXPLOSION

| | |
|---|---|
| Id | `0xF79F5B8B` |
| Group | 0 |
| Kind (xboxsx-930) | 289 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_ENTITY_EXPLOSION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 288 [EVENT_STUNT_JUMP](EVENT_STUNT_JUMP.md), kind 290 [EVENT_PLAYER_EXPLOSION](EVENT_PLAYER_EXPLOSION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
