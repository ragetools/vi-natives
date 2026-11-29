---
group: 0
kind: 302
id: "0x40702B55"
---
## EVENT_INVENTORY_ITEM_PICKED_UP

| | |
|---|---|
| Id | `0x40702B55` |
| Group | 0 |
| Kind (xboxsx-930) | 302 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INVENTORY_ITEM_PICKED_UP")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 301 [EVENT_CARRIABLE_UPDATE_CARRY_STATE](EVENT_CARRIABLE_UPDATE_CARRY_STATE.md), kind 303 [EVENT_INVENTORY_ITEM_REMOVED](EVENT_INVENTORY_ITEM_REMOVED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
