---
group: 0
kind: 171
id: "0x561A9F4D"
---
## EVENT_SHOCKING_PLAYER_CLIMB

| | |
|---|---|
| Id | `0x561A9F4D` |
| Group | 0 |
| Kind (xboxsx-930) | 171 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLAYER_CLIMB")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 170 [EVENT_SHOCKING_PLAYER_LAND](EVENT_SHOCKING_PLAYER_LAND.md), kind 172 [EVENT_SHOCKING_PED_KNOCKED_INTO_BY_PLAYER](EVENT_SHOCKING_PED_KNOCKED_INTO_BY_PLAYER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
