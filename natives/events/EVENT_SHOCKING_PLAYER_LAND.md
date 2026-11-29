---
group: 0
kind: 170
id: "0x22826952"
---
## EVENT_SHOCKING_PLAYER_LAND

| | |
|---|---|
| Id | `0x22826952` |
| Group | 0 |
| Kind (xboxsx-930) | 170 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLAYER_LAND")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 169 [EVENT_SHOCKING_PED_JUMP](EVENT_SHOCKING_PED_JUMP.md), kind 171 [EVENT_SHOCKING_PLAYER_CLIMB](EVENT_SHOCKING_PLAYER_CLIMB.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
