---
group: 0
kind: 301
id: "0x48061112"
---
## EVENT_CARRIABLE_UPDATE_CARRY_STATE

| | |
|---|---|
| Id | `0x48061112` |
| Group | 0 |
| Kind (xboxsx-930) | 301 |
| Seen while the game ran | yes |
| Data size | 68 bytes |

The id is `joaat("EVENT_CARRIABLE_UPDATE_CARRY_STATE")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 300 [EVENT_SADDLE_TRANSFER](EVENT_SADDLE_TRANSFER.md), kind 302 [EVENT_INVENTORY_ITEM_PICKED_UP](EVENT_INVENTORY_ITEM_PICKED_UP.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 68.
