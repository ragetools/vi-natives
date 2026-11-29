---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_CURRENT_PLAYER_SCRIPT_AREA_OF_TYPE

```c
// 0x4C4D76F1366EEE3A
BOOL _GET_CURRENT_PLAYER_SCRIPT_AREA_OF_TYPE(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF020",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_CURRENT_PLAYER_SCRIPT_AREA_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&out16, slot <= 9) -> bool: local player component FUN_144da6540 +0x13FC[slot] = script area id, FUN_144f1f810 area, FUN_144f93d60(ext list, 0x91), FUN_1413be3e0 copies {id, ext+8 or lookup, 0, ext+0x20}; scripts pass slot 4 and compare out to 0x53D45990 / 0xDB11C23A beside GET_PLAYER_WANTED_LEVEL; sorts after GET_CURRENT_PLAYER_ID"
}
```
