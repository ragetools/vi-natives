---
group: 0
kind: 63
id: "0xFEC2C77B"
---
## EVENT_LEADER_ENTERED_CAR_AS_DRIVER

| | |
|---|---|
| Id | `0xFEC2C77B` |
| Group | 0 |
| Kind (xboxsx-930) | 63 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LEADER_ENTERED_CAR_AS_DRIVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 62 [EVENT_BOLAS_HIT](EVENT_BOLAS_HIT.md), kind 64 [EVENT_LEADER_ENTERED_COVER](EVENT_LEADER_ENTERED_COVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
