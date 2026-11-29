---
group: 0
kind: 53
id: "0xE4545337"
---
## EVENT_INJURED_DRIVER

| | |
|---|---|
| Id | `0xE4545337` |
| Group | 0 |
| Kind (xboxsx-930) | 53 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_INJURED_DRIVER")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 52 [EVENT_INJURED_RIDER](EVENT_INJURED_RIDER.md), kind 54 [EVENT_INJURED_OWNER](EVENT_INJURED_OWNER.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
