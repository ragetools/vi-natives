---
group: 0
kind: 11
id: "0x482D087A"
---
## EVENT_SHOCKING_PED_PLANTING_EXPLOSIVE

| | |
|---|---|
| Id | `0x482D087A` |
| Group | 0 |
| Kind (xboxsx-930) | 11 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_PED_PLANTING_EXPLOSIVE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 10 [EVENT_INTERACTION_ACTION](EVENT_INTERACTION_ACTION.md), kind 12 [EVENT_SHOCKING_PLANTED_EXPLOSIVE](EVENT_SHOCKING_PLANTED_EXPLOSIVE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
