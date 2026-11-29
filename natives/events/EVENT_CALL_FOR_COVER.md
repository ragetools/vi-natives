---
group: 0
kind: 23
id: "0x8B162B76"
---
## EVENT_CALL_FOR_COVER

| | |
|---|---|
| Id | `0x8B162B76` |
| Group | 0 |
| Kind (xboxsx-930) | 23 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CALL_FOR_COVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 22 [EVENT_CALL_FOR_BACKUP](EVENT_CALL_FOR_BACKUP.md), kind 24 [_0xD6704AEB](_0xD6704AEB.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
