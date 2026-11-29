---
group: 0
kind: 155
id: "0x34EF1AA6"
---
## EVENT_SHOCKING_ENGINE_REVVED

| | |
|---|---|
| Id | `0x34EF1AA6` |
| Group | 0 |
| Kind (xboxsx-930) | 155 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_ENGINE_REVVED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 154 [EVENT_SHOCKING_BICYCLE_ON_PAVEMENT](EVENT_SHOCKING_BICYCLE_ON_PAVEMENT.md), kind 156 [EVENT_SHOCKING_ENTERED_INTERIOR](EVENT_SHOCKING_ENTERED_INTERIOR.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
