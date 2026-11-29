---
group: 0
kind: 316
id: "0xAE1E92AB"
---
## EVENT_WAIT_FOR_INTERACTION

| | |
|---|---|
| Id | `0xAE1E92AB` |
| Group | 0 |
| Kind (xboxsx-930) | 316 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_WAIT_FOR_INTERACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 315 [EVENT_DEBUG_SETUP_CUTSCENE_WORLD_STATE](EVENT_DEBUG_SETUP_CUTSCENE_WORLD_STATE.md), kind 317 [EVENT_CHALLENGE_REWARD](EVENT_CHALLENGE_REWARD.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
