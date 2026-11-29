---
group: 0
kind: 237
id: "0xD010B1D3"
---
## EVENT_SHOCKING_SIREN

| | |
|---|---|
| Id | `0xD010B1D3` |
| Group | 0 |
| Kind (xboxsx-930) | 237 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SIREN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 236 [EVENT_SHOCKING_SHOP_ROBBED](EVENT_SHOCKING_SHOP_ROBBED.md), kind 238 [EVENT_SHOCKING_SPEECH](EVENT_SHOCKING_SPEECH.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
