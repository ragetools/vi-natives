---
group: 0
kind: 295
id: "0x1F689142"
---
## EVENT_GET_UP

| | |
|---|---|
| Id | `0x1F689142` |
| Group | 0 |
| Kind (xboxsx-930) | 295 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_GET_UP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 294 [EVENT_HOGTIED](EVENT_HOGTIED.md), kind 296 [EVENT_LOOT](EVENT_LOOT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
