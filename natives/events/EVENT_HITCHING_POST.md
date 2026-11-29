---
group: 0
kind: 76
id: "0xF1A5E555"
---
## EVENT_HITCHING_POST

| | |
|---|---|
| Id | `0xF1A5E555` |
| Group | 0 |
| Kind (xboxsx-930) | 76 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_HITCHING_POST")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 75 [EVENT_ON_FIRE](EVENT_ON_FIRE.md), kind 77 [EVENT_HITCH_ANIMAL](EVENT_HITCH_ANIMAL.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
