---
group: 0
kind: 153
id: "0x6F129DD3"
---
## EVENT_SHOCKING_DRIVING_ON_PAVEMENT

| | |
|---|---|
| Id | `0x6F129DD3` |
| Group | 0 |
| Kind (xboxsx-930) | 153 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_DRIVING_ON_PAVEMENT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 152 [EVENT_SHOCKING_DOOR_BROKEN](EVENT_SHOCKING_DOOR_BROKEN.md), kind 154 [EVENT_SHOCKING_BICYCLE_ON_PAVEMENT](EVENT_SHOCKING_BICYCLE_ON_PAVEMENT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
