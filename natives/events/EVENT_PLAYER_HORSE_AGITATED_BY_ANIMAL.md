---
group: 0
kind: 329
id: "0x62AE6A25"
---
## EVENT_PLAYER_HORSE_AGITATED_BY_ANIMAL

| | |
|---|---|
| Id | `0x62AE6A25` |
| Group | 0 |
| Kind (xboxsx-930) | 329 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_HORSE_AGITATED_BY_ANIMAL")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 328 [EVENT_TRIGGERED_ANIMAL_WRITHE](EVENT_TRIGGERED_ANIMAL_WRITHE.md), kind 330 [EVENT_MOUNT_DAMAGED_BY_PLAYER](EVENT_MOUNT_DAMAGED_BY_PLAYER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
