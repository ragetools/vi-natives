---
group: 0
kind: 331
id: "0x50870403"
---
## EVENT_CHALLENGE_GOAL_COMPLETE

| | |
|---|---|
| Id | `0x50870403` |
| Group | 0 |
| Kind (xboxsx-930) | 331 |
| Seen while the game ran | yes |
| Data size | 4 bytes |

The id is `joaat("EVENT_CHALLENGE_GOAL_COMPLETE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 330 [EVENT_MOUNT_DAMAGED_BY_PLAYER](EVENT_MOUNT_DAMAGED_BY_PLAYER.md), kind 332 [EVENT_CHALLENGE_GOAL_UPDATE](EVENT_CHALLENGE_GOAL_UPDATE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 4.
