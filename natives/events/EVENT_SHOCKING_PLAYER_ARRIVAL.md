---
group: 0
kind: 204
id: "0xDCB7F381"
---
## EVENT_SHOCKING_PLAYER_ARRIVAL

| | |
|---|---|
| Id | `0xDCB7F381` |
| Group | 0 |
| Kind (xboxsx-930) | 204 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLAYER_ARRIVAL")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 203 [EVENT_SHOCKING_PLANE_FLY_BY](EVENT_SHOCKING_PLANE_FLY_BY.md), kind 205 [EVENT_SHOCKING_PLAYER_GRIEFING](EVENT_SHOCKING_PLAYER_GRIEFING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
