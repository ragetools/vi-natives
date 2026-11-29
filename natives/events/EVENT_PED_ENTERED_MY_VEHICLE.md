---
group: 0
kind: 86
id: "0xCF6A7DF9"
---
## EVENT_PED_ENTERED_MY_VEHICLE

| | |
|---|---|
| Id | `0xCF6A7DF9` |
| Group | 0 |
| Kind (xboxsx-930) | 86 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PED_ENTERED_MY_VEHICLE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 85 [EVENT_PED_COLLISION_WITH_PLAYER](EVENT_PED_COLLISION_WITH_PLAYER.md), kind 87 [EVENT_PED_JACKING_MY_VEHICLE](EVENT_PED_JACKING_MY_VEHICLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
