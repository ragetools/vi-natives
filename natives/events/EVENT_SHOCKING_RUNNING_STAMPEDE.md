---
group: 0
kind: 216
id: "0x9CDBB3EE"
---
## EVENT_SHOCKING_RUNNING_STAMPEDE

| | |
|---|---|
| Id | `0x9CDBB3EE` |
| Group | 0 |
| Kind (xboxsx-930) | 216 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_RUNNING_STAMPEDE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 215 [EVENT_SHOCKING_REACTION_TEST_HIGH](EVENT_SHOCKING_REACTION_TEST_HIGH.md), kind 217 [EVENT_SHOCKING_SEEN_CAR_STOLEN](EVENT_SHOCKING_SEEN_CAR_STOLEN.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
