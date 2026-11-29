---
group: 0
kind: 154
id: "0xE7D6243E"
---
## EVENT_SHOCKING_BICYCLE_ON_PAVEMENT

| | |
|---|---|
| Id | `0xE7D6243E` |
| Group | 0 |
| Kind (xboxsx-930) | 154 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_BICYCLE_ON_PAVEMENT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 153 [EVENT_SHOCKING_DRIVING_ON_PAVEMENT](EVENT_SHOCKING_DRIVING_ON_PAVEMENT.md), kind 155 [EVENT_SHOCKING_ENGINE_REVVED](EVENT_SHOCKING_ENGINE_REVVED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
