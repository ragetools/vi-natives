---
group: 0
kind: 120
id: "0x2AFDF363"
---
## EVENT_PULLED_FROM_MOUNT

| | |
|---|---|
| Id | `0x2AFDF363` |
| Group | 0 |
| Kind (xboxsx-930) | 120 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PULLED_FROM_MOUNT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 119 [EVENT_PROVIDING_COVER](EVENT_PROVIDING_COVER.md), kind 121 [EVENT_RAN_OVER_PED](EVENT_RAN_OVER_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
