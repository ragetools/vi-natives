---
group: 0
kind: 152
id: "0xD5E05F36"
---
## EVENT_SHOCKING_DOOR_BROKEN

| | |
|---|---|
| Id | `0xD5E05F36` |
| Group | 0 |
| Kind (xboxsx-930) | 152 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_DOOR_BROKEN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 151 [EVENT_SHOCKING_DOOR_BARGED_OPEN](EVENT_SHOCKING_DOOR_BARGED_OPEN.md), kind 153 [EVENT_SHOCKING_DRIVING_ON_PAVEMENT](EVENT_SHOCKING_DRIVING_ON_PAVEMENT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
