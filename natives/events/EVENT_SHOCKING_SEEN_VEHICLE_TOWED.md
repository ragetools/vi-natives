---
group: 0
kind: 231
id: "0x60A9A21C"
---
## EVENT_SHOCKING_SEEN_VEHICLE_TOWED

| | |
|---|---|
| Id | `0x60A9A21C` |
| Group | 0 |
| Kind (xboxsx-930) | 231 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_VEHICLE_TOWED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 230 [EVENT_HOSTAGE_ACTION](EVENT_HOSTAGE_ACTION.md), kind 232 [_0xEE97FCE0](_0xEE97FCE0.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
