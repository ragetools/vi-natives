---
group: 0
kind: 238
id: "0x4E24D5C5"
---
## EVENT_SHOCKING_SPEECH

| | |
|---|---|
| Id | `0x4E24D5C5` |
| Group | 0 |
| Kind (xboxsx-930) | 238 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SPEECH")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 237 [EVENT_SHOCKING_SIREN](EVENT_SHOCKING_SIREN.md), kind 239 [EVENT_SHOCKING_STRANGE_OUTFIT](EVENT_SHOCKING_STRANGE_OUTFIT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
