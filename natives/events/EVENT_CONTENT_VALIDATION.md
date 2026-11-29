---
group: 0
kind: 370
id: "0x90C49B4C"
---
## EVENT_CONTENT_VALIDATION

| | |
|---|---|
| Id | `0x90C49B4C` |
| Group | 0 |
| Kind (xboxsx-930) | 370 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_CONTENT_VALIDATION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 369 [EVENT_CONTENT_REGISTRATION](EVENT_CONTENT_REGISTRATION.md), kind 371 [_0x58FF10FF](_0x58FF10FF.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
