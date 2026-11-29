---
group: 0
kind: 156
id: "0x36EF5D7E"
---
## EVENT_SHOCKING_ENTERED_INTERIOR

| | |
|---|---|
| Id | `0x36EF5D7E` |
| Group | 0 |
| Kind (xboxsx-930) | 156 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_ENTERED_INTERIOR")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 155 [EVENT_SHOCKING_ENGINE_REVVED](EVENT_SHOCKING_ENGINE_REVVED.md), kind 157 [EVENT_SHOCKING_ENTITY_LASSOED](EVENT_SHOCKING_ENTITY_LASSOED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
