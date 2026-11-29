---
group: 0
kind: 66
id: "0x498E3C84"
---
## EVENT_LEADER_HOLSTERED_WEAPON

| | |
|---|---|
| Id | `0x498E3C84` |
| Group | 0 |
| Kind (xboxsx-930) | 66 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LEADER_HOLSTERED_WEAPON")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 65 [EVENT_LEADER_EXITED_CAR_AS_DRIVER](EVENT_LEADER_EXITED_CAR_AS_DRIVER.md), kind 67 [EVENT_LEADER_LEFT_COVER](EVENT_LEADER_LEFT_COVER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
