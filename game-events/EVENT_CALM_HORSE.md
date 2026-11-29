---
group: 0
kind: 20
id: "0x81174BE7"
---
## EVENT_CALM_HORSE

| | |
|---|---|
| Id | `0x81174BE7` |
| Group | 0 |
| Kind (xboxsx-930) | 20 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CALM_HORSE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 19 [EVENT_ANIMAL_PROVOKED](EVENT_ANIMAL_PROVOKED.md), kind 21 [EVENT_PLAYER_IN_CLOSE_PROXIMITY_TO_HORSE](EVENT_PLAYER_IN_CLOSE_PROXIMITY_TO_HORSE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
