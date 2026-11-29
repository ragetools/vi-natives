---
group: 0
kind: 247
id: "0x920F5EDC"
---
## EVENT_SHOCKING_WEAPON_DRAWN

| | |
|---|---|
| Id | `0x920F5EDC` |
| Group | 0 |
| Kind (xboxsx-930) | 247 |
| Seen while the game ran | no |
| Data size | unknown |

The id is `joaat("EVENT_SHOCKING_WEAPON_DRAWN")`: the name was matched as a whole phrase (a native name, a parser enum value name or a dictionary word).

Neighbours in the engine table: kind 246 [EVENT_SHOCKING_VISIBLE_LIT_EXPLOSIVE](EVENT_SHOCKING_VISIBLE_LIT_EXPLOSIVE.md), kind 248 [EVENT_SHOCKING_WITNESS_CALL_FOR_LAW](EVENT_SHOCKING_WITNESS_CALL_FOR_LAW.md).

## Reading it

A script that receives the event reads its payload with `GET_EVENT_DATA(group, index, buffer, size)`.
