---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHT_INTERIOR_ONLY

```c
// 0x8472E3D7B337BF50
void _SET_LIGHT_INTERIOR_ONLY(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506A30",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_INTERIOR_ONLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light,bool) -> FUN_1445123c0: entry byte +0x41, dirty +0x81; gamemodes passes 0/1; property unknown, name sorts between INTENSITY and POSITION"
}
```
