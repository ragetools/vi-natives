---
group: 0
kind: 50
id: "0x15101E7B"
---
## EVENT_HOGTIED_ENTITY_PICKED_UP

| | |
|---|---|
| Id | `0x15101E7B` |
| Group | 0 |
| Kind (xboxsx-930) | 50 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HOGTIED_ENTITY_PICKED_UP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 49 [EVENT_HELP_AMBIENT_FRIEND](EVENT_HELP_AMBIENT_FRIEND.md), kind 51 [EVENT_INJURED_CRY_FOR_HELP](EVENT_INJURED_CRY_FOR_HELP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
