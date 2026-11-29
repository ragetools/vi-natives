---
group: 0
kind: 77
id: "0x9D8ECCC2"
---
## EVENT_HITCH_ANIMAL

| | |
|---|---|
| Id | `0x9D8ECCC2` |
| Group | 0 |
| Kind (xboxsx-930) | 77 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HITCH_ANIMAL")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 76 [EVENT_HITCHING_POST](EVENT_HITCHING_POST.md), kind 78 [EVENT_CATCH_ITEM](EVENT_CATCH_ITEM.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
