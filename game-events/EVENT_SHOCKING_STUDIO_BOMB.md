---
group: 0
kind: 240
id: "0x8822BA19"
---
## EVENT_SHOCKING_STUDIO_BOMB

| | |
|---|---|
| Id | `0x8822BA19` |
| Group | 0 |
| Kind (xboxsx-930) | 240 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_STUDIO_BOMB")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 239 [EVENT_SHOCKING_STRANGE_OUTFIT](EVENT_SHOCKING_STRANGE_OUTFIT.md), kind 241 [EVENT_SHOCKING_TRAIN_WHISTLE](EVENT_SHOCKING_TRAIN_WHISTLE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
