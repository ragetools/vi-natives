---
group: 0
kind: 64
id: "0x9B29C3AA"
---
## EVENT_LEADER_ENTERED_COVER

| | |
|---|---|
| Id | `0x9B29C3AA` |
| Group | 0 |
| Kind (xboxsx-930) | 64 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LEADER_ENTERED_COVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 63 [EVENT_LEADER_ENTERED_CAR_AS_DRIVER](EVENT_LEADER_ENTERED_CAR_AS_DRIVER.md), kind 65 [EVENT_LEADER_EXITED_CAR_AS_DRIVER](EVENT_LEADER_EXITED_CAR_AS_DRIVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
