---
group: 0
kind: 217
id: "0x0460F8F4"
---
## EVENT_SHOCKING_SEEN_CAR_STOLEN

| | |
|---|---|
| Id | `0x0460F8F4` |
| Group | 0 |
| Kind (xboxsx-930) | 217 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_CAR_STOLEN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 216 [EVENT_SHOCKING_RUNNING_STAMPEDE](EVENT_SHOCKING_RUNNING_STAMPEDE.md), kind 218 [EVENT_SHOCKING_SEEN_CONFRONTATION](EVENT_SHOCKING_SEEN_CONFRONTATION.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
