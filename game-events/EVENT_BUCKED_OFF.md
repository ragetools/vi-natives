---
group: 0
kind: 304
id: "0x54772845"
---
## EVENT_BUCKED_OFF

| | |
|---|---|
| Id | `0x54772845` |
| Group | 0 |
| Kind (xboxsx-930) | 304 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_BUCKED_OFF")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 303 [EVENT_INVENTORY_ITEM_REMOVED](EVENT_INVENTORY_ITEM_REMOVED.md), kind 305 [EVENT_MOUNT_OVERSPURRED](EVENT_MOUNT_OVERSPURRED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
