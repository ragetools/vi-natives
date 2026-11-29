---
group: 0
kind: 235
id: "0x79D537BA"
---
## EVENT_SHOCKING_WINDOW_SMASHED

| | |
|---|---|
| Id | `0x79D537BA` |
| Group | 0 |
| Kind (xboxsx-930) | 235 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_WINDOW_SMASHED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 234 [EVENT_SHOCKING_SUBMERGED_VEHICLE](EVENT_SHOCKING_SUBMERGED_VEHICLE.md), kind 236 [EVENT_SHOCKING_SHOP_ROBBED](EVENT_SHOCKING_SHOP_ROBBED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
