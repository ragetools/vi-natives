---
group: 0
kind: 288
id: "0x0D2C1A3D"
---
## EVENT_STUNT_JUMP

| | |
|---|---|
| Id | `0x0D2C1A3D` |
| Group | 0 |
| Kind (xboxsx-930) | 288 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_STUNT_JUMP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 287 [_0x68E996AB](_0x68E996AB.md), kind 289 [EVENT_ENTITY_EXPLOSION](EVENT_ENTITY_EXPLOSION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
