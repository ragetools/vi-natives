---
group: 0
kind: 165
id: "0xDCF8FE39"
---
## EVENT_SHOT_FIRED

| | |
|---|---|
| Id | `0xDCF8FE39` |
| Group | 0 |
| Kind (xboxsx-930) | 165 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOT_FIRED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 164 [EVENT_SHOCKING_FLEEING_VEHICLE](EVENT_SHOCKING_FLEEING_VEHICLE.md), kind 166 [EVENT_SHOCKING_HELICOPTER_OVERHEAD](EVENT_SHOCKING_HELICOPTER_OVERHEAD.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
