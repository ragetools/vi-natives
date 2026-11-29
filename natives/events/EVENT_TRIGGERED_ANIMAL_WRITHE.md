---
group: 0
kind: 328
id: "0x6A5A17E5"
---
## EVENT_TRIGGERED_ANIMAL_WRITHE

| | |
|---|---|
| Id | `0x6A5A17E5` |
| Group | 0 |
| Kind (xboxsx-930) | 328 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_TRIGGERED_ANIMAL_WRITHE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 327 [EVENT_REVIVE_ENTITY](EVENT_REVIVE_ENTITY.md), kind 329 [EVENT_PLAYER_HORSE_AGITATED_BY_ANIMAL](EVENT_PLAYER_HORSE_AGITATED_BY_ANIMAL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
