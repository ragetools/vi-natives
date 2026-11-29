---
group: 0
kind: 51
id: "0x2336D225"
---
## EVENT_INJURED_CRY_FOR_HELP

| | |
|---|---|
| Id | `0x2336D225` |
| Group | 0 |
| Kind (xboxsx-930) | 51 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INJURED_CRY_FOR_HELP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 50 [EVENT_HOGTIED_ENTITY_PICKED_UP](EVENT_HOGTIED_ENTITY_PICKED_UP.md), kind 52 [EVENT_INJURED_RIDER](EVENT_INJURED_RIDER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
