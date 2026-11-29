---
group: 0
kind: 138
id: "0xE802558B"
---
## EVENT_SHOCKING_CAR_ALARM

| | |
|---|---|
| Id | `0xE802558B` |
| Group | 0 |
| Kind (xboxsx-930) | 138 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_CAR_ALARM")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 137 [EVENT_SHOCKING_BEAT_TERRIFYING](EVENT_SHOCKING_BEAT_TERRIFYING.md), kind 139 [EVENT_SHOCKING_PURSUIT](EVENT_SHOCKING_PURSUIT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
