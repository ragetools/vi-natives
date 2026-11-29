---
group: 0
kind: 355
id: "0x6C92E3EA"
---
## EVENT_REGION_CHANGED

| | |
|---|---|
| Id | `0x6C92E3EA` |
| Group | 0 |
| Kind (xboxsx-930) | 355 |
| Seen while the game ran | yes |
| Data size | 48 bytes |

The id is `joaat("EVENT_REGION_CHANGED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 354 [EVENT_ACQUAINTANCE_PED_SPOTTED](EVENT_ACQUAINTANCE_PED_SPOTTED.md), kind 356 [_0xA7EFE1E9](_0xA7EFE1E9.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`, `size` up to 48.
