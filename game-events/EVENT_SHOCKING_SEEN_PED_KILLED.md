---
group: 0
kind: 226
id: "0x66A7602B"
---
## EVENT_SHOCKING_SEEN_PED_KILLED

| | |
|---|---|
| Id | `0x66A7602B` |
| Group | 0 |
| Kind (xboxsx-930) | 226 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_PED_KILLED")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 225 [_0xC1A3AC57](_0xC1A3AC57.md), kind 227 [EVENT_SHOCKING_SEEN_PED_LOOTED](EVENT_SHOCKING_SEEN_PED_LOOTED.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
