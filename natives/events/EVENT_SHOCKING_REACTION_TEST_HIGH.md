---
group: 0
kind: 215
id: "0x5152FFF9"
---
## EVENT_SHOCKING_REACTION_TEST_HIGH

| | |
|---|---|
| Id | `0x5152FFF9` |
| Group | 0 |
| Kind (xboxsx-930) | 215 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_REACTION_TEST_HIGH")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 214 [EVENT_SHOCKING_REACTION_TEST_MEDIUM](EVENT_SHOCKING_REACTION_TEST_MEDIUM.md), kind 216 [EVENT_SHOCKING_RUNNING_STAMPEDE](EVENT_SHOCKING_RUNNING_STAMPEDE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
