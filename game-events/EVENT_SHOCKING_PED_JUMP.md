---
group: 0
kind: 169
id: "0xF4B240AF"
---
## EVENT_SHOCKING_PED_JUMP

| | |
|---|---|
| Id | `0xF4B240AF` |
| Group | 0 |
| Kind (xboxsx-930) | 169 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_JUMP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 168 [EVENT_SHOCKING_PED_FALLING](EVENT_SHOCKING_PED_FALLING.md), kind 170 [EVENT_SHOCKING_PLAYER_LAND](EVENT_SHOCKING_PLAYER_LAND.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
