---
group: 0
kind: 191
id: "0x47A1719B"
---
## EVENT_SHOCKING_MOUNT_STOLEN

| | |
|---|---|
| Id | `0x47A1719B` |
| Group | 0 |
| Kind (xboxsx-930) | 191 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_MOUNT_STOLEN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 190 [_0xDADC8A7D](_0xDADC8A7D.md), kind 192 [EVENT_SHOCKING_MUGGING](EVENT_SHOCKING_MUGGING.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
