---
group: 0
kind: 65
id: "0xFBE1BD43"
---
## EVENT_LEADER_EXITED_CAR_AS_DRIVER

| | |
|---|---|
| Id | `0xFBE1BD43` |
| Group | 0 |
| Kind (xboxsx-930) | 65 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LEADER_EXITED_CAR_AS_DRIVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 64 [EVENT_LEADER_ENTERED_COVER](EVENT_LEADER_ENTERED_COVER.md), kind 66 [EVENT_LEADER_HOLSTERED_WEAPON](EVENT_LEADER_HOLSTERED_WEAPON.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
