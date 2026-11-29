---
group: 0
kind: 140
id: "0x7951C37A"
---
## EVENT_SHOCKING_CAR_CRASH

| | |
|---|---|
| Id | `0x7951C37A` |
| Group | 0 |
| Kind (xboxsx-930) | 140 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_CAR_CRASH")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 139 [EVENT_SHOCKING_PURSUIT](EVENT_SHOCKING_PURSUIT.md), kind 141 [_0x224795FB](_0x224795FB.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
