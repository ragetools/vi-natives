---
group: 0
kind: 218
id: "0xAF16E7CE"
---
## EVENT_SHOCKING_SEEN_CONFRONTATION

| | |
|---|---|
| Id | `0xAF16E7CE` |
| Group | 0 |
| Kind (xboxsx-930) | 218 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_CONFRONTATION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 217 [EVENT_SHOCKING_SEEN_CAR_STOLEN](EVENT_SHOCKING_SEEN_CAR_STOLEN.md), kind 219 [EVENT_SHOCKING_SEEN_GANG_FIGHT](EVENT_SHOCKING_SEEN_GANG_FIGHT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
