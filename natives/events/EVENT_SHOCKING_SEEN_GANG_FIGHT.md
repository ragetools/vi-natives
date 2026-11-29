---
group: 0
kind: 219
id: "0xCB6E929C"
---
## EVENT_SHOCKING_SEEN_GANG_FIGHT

| | |
|---|---|
| Id | `0xCB6E929C` |
| Group | 0 |
| Kind (xboxsx-930) | 219 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_SEEN_GANG_FIGHT")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 218 [EVENT_SHOCKING_SEEN_CONFRONTATION](EVENT_SHOCKING_SEEN_CONFRONTATION.md), kind 220 [EVENT_SHOCKING_SEEN_INSULT](EVENT_SHOCKING_SEEN_INSULT.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
