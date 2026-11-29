---
group: 0
kind: 203
id: "0x26CA459A"
---
## EVENT_SHOCKING_PLANE_FLY_BY

| | |
|---|---|
| Id | `0x26CA459A` |
| Group | 0 |
| Kind (xboxsx-930) | 203 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PLANE_FLY_BY")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 202 [EVENT_SHOCKING_PED_TIED_BY_BOLAS](EVENT_SHOCKING_PED_TIED_BY_BOLAS.md), kind 204 [EVENT_SHOCKING_PLAYER_ARRIVAL](EVENT_SHOCKING_PLAYER_ARRIVAL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
