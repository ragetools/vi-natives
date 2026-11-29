---
group: 0
kind: 92
id: "0x6BFF0006"
---
## EVENT_PLAYER_ANTAGONIZED_PED

| | |
|---|---|
| Id | `0x6BFF0006` |
| Group | 0 |
| Kind (xboxsx-930) | 92 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLAYER_ANTAGONIZED_PED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 91 [EVENT_PLACE_CARRIABLE_ONTO_PARENT](EVENT_PLACE_CARRIABLE_ONTO_PARENT.md), kind 93 [EVENT_PLAYER_ESCALATED_PED](EVENT_PLAYER_ESCALATED_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
