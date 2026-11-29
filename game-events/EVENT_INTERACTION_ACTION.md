---
group: 0
kind: 10
id: "0x490A6D76"
---
## EVENT_INTERACTION_ACTION

| | |
|---|---|
| Id | `0x490A6D76` |
| Group | 0 |
| Kind (xboxsx-930) | 10 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INTERACTION_ACTION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 9 [EVENT_INTERACTION](EVENT_INTERACTION.md), kind 11 [EVENT_SHOCKING_PED_PLANTING_EXPLOSIVE](EVENT_SHOCKING_PED_PLANTING_EXPLOSIVE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
