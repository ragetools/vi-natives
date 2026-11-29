---
group: 0
kind: 110
id: "0x880C5B5C"
---
## EVENT_PLAYER_APPROACHED

| | |
|---|---|
| Id | `0x880C5B5C` |
| Group | 0 |
| Kind (xboxsx-930) | 110 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_APPROACHED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 109 [EVENT_PLAYER_ON_ROOFTOP](EVENT_PLAYER_ON_ROOFTOP.md), kind 111 [EVENT_PLAYER_SIM_UPDATE](EVENT_PLAYER_SIM_UPDATE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
