---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_SCREEN_ENABLED_ON_MAP_ENTITY

```c
// 0xBF35B4D438C3A2A1
void _SET_SCREEN_ENABLED_ON_MAP_ENTITY(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16CD0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_SCREEN_ENABLED_ON_MAP_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (map entity handle, BOOL): FUN_143c21b20 resolves the handle (record word +8 == 0x3d -> entity) and thunk_FUN_142616860 sets state on it; stuntpromoterlaunchparty calls it right after E309 put a bink movie on the same handle (from 0x3980B5AE465105CB, closest map object); meaning a guess"
}
```
