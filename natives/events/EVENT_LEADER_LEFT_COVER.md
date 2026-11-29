---
group: 0
kind: 67
id: "0x46E90A03"
---
## EVENT_LEADER_LEFT_COVER

| | |
|---|---|
| Id | `0x46E90A03` |
| Group | 0 |
| Kind (xboxsx-930) | 67 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_LEADER_LEFT_COVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 66 [EVENT_LEADER_HOLSTERED_WEAPON](EVENT_LEADER_HOLSTERED_WEAPON.md), kind 68 [EVENT_LEADER_UNHOLSTERED_WEAPON](EVENT_LEADER_UNHOLSTERED_WEAPON.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
