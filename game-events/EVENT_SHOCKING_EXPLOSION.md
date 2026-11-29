---
group: 0
kind: 160
id: "0x0CF2ED23"
---
## EVENT_SHOCKING_EXPLOSION

| | |
|---|---|
| Id | `0x0CF2ED23` |
| Group | 0 |
| Kind (xboxsx-930) | 160 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_EXPLOSION")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 159 [EVENT_SHOCKING_EQUIPPED_MASK](EVENT_SHOCKING_EQUIPPED_MASK.md), kind 161 [EVENT_SHOCKING_FIRE](EVENT_SHOCKING_FIRE.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
