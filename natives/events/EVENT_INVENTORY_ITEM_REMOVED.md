---
group: 0
kind: 303
id: "0x59B9C9D6"
---
## EVENT_INVENTORY_ITEM_REMOVED

| | |
|---|---|
| Id | `0x59B9C9D6` |
| Group | 0 |
| Kind (xboxsx-930) | 303 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INVENTORY_ITEM_REMOVED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 302 [EVENT_INVENTORY_ITEM_PICKED_UP](EVENT_INVENTORY_ITEM_PICKED_UP.md), kind 304 [EVENT_BUCKED_OFF](EVENT_BUCKED_OFF.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
