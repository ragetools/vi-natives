---
group: 0
kind: 91
id: "0x4086BF1A"
---
## EVENT_PLACE_CARRIABLE_ONTO_PARENT

| | |
|---|---|
| Id | `0x4086BF1A` |
| Group | 0 |
| Kind (xboxsx-930) | 91 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_PLACE_CARRIABLE_ONTO_PARENT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 90 [EVENT_PICKUP_CARRIABLE](EVENT_PICKUP_CARRIABLE.md), kind 92 [EVENT_PLAYER_ANTAGONIZED_PED](EVENT_PLAYER_ANTAGONIZED_PED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
