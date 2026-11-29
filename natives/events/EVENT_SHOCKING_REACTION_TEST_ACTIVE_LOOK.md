---
group: 0
kind: 343
id: "0x522C988B"
---
## EVENT_SHOCKING_REACTION_TEST_ACTIVE_LOOK

| | |
|---|---|
| Id | `0x522C988B` |
| Group | 0 |
| Kind (xboxsx-930) | 343 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_REACTION_TEST_ACTIVE_LOOK")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 342 [EVENT_SHOCKING_PLAYER_REVIVED](EVENT_SHOCKING_PLAYER_REVIVED.md), kind 344 [EVENT_PROCEDURAL_REACTION](EVENT_PROCEDURAL_REACTION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
