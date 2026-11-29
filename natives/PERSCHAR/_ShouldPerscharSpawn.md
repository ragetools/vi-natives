---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SHOULD_PERSCHAR_SPAWN

```c
// 0x1EACA8EBBB21066A
BOOL _SHOULD_PERSCHAR_SPAWN(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BDBFC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PERSCHAR::_SHOULD_PERSCHAR_SPAWN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash,int)->bool: FUN_144bde9b0 looks the record up (FUN_144fcd1c0), builds a key from the int (FUN_14012f050) and returns FUN_141f7f530(key); one call with the hash of the player's perschar; bracket 0x62F1 (_SHOULD_PED_DEFER_INTERACTION low) < x < 0xBCFB < SPAWNPOINTS_GET_SEARCH_RESULT; the earlier model word"
}
```
