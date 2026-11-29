---
group: 0
kind: 330
id: "0x86EF65CE"
---
## EVENT_MOUNT_DAMAGED_BY_PLAYER

| | |
|---|---|
| Id | `0x86EF65CE` |
| Group | 0 |
| Kind (xboxsx-930) | 330 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_MOUNT_DAMAGED_BY_PLAYER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 329 [EVENT_PLAYER_HORSE_AGITATED_BY_ANIMAL](EVENT_PLAYER_HORSE_AGITATED_BY_ANIMAL.md), kind 331 [EVENT_CHALLENGE_GOAL_COMPLETE](EVENT_CHALLENGE_GOAL_COMPLETE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
