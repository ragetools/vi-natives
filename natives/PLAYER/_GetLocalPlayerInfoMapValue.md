---
ns: PLAYER
aliases: ["GET_LOCKON_TARGET_IS_VALID"]
confidence: rage.tools estimate low
---
## _GET_LOCAL_PLAYER_INFO_MAP_VALUE

```c
// 0xD23AE8BF4D6DF467
BOOL _GET_LOCAL_PLAYER_INFO_MAP_VALUE(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FFC60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_LOCAL_PLAYER_INFO_MAP_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144517c70: hash map in the object at *DAT_149e25720 (+0x20 count, +0x28 groups of 0x410) looked up by key (helper shared with _GET_PARTNER_PLAYER_CHARACTER_HASH), writes +0x38 and returns true; script class pairs it with 0x6554"
}
```
