---
group: 0
kind: 178
id: "0xEA11669E"
---
## EVENT_SHOCKING_HORSE_FLEE_FROM_PLAYER_PROMPT

| | |
|---|---|
| Id | `0xEA11669E` |
| Group | 0 |
| Kind (xboxsx-930) | 178 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_HORSE_FLEE_FROM_PLAYER_PROMPT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 177 [EVENT_SHOCKING_HORSE_REARED](EVENT_SHOCKING_HORSE_REARED.md), kind 179 [EVENT_SHOCKING_THROWN_FROM_HORSE](EVENT_SHOCKING_THROWN_FROM_HORSE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
