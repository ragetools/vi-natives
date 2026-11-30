---
ns: OBJECT
aliases: ["_SET_DOOR_CONFIG"]
confidence: rage.tools estimate low
---
## _SET_DOOR_ACCESS_GROUP

```c
// 0xC42EE9A73E81C1EC
void _SET_DOOR_ACCESS_GROUP(Any p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD6C60",
 "calls": 132,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_DOOR_ACCESS_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "door id -> door record; hash (0x432DBE4B or 0) looked up in table 0x147c22948, index stored +0x106, arg3 at +0x107; both feed the door state bits (FUN_1412191d0). Scripts call it beside _SET_DOOR_FLAG on _GET_DOOR_FROM_HASH doors. Noun is a guess."
}
```
