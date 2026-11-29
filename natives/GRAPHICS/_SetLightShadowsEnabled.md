---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHT_SHADOWS_ENABLED

```c
// 0xFD87F42BFDE69021
void _SET_LIGHT_SHADOWS_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506AE0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_SHADOWS_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light,bool) -> FUN_144512360: entry byte +0x42, dirty +0x81; property unknown, name sorts between POSITION and TANGENT"
}
```
