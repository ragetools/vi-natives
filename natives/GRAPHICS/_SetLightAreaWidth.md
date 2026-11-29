---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_LIGHT_AREA_WIDTH

```c
// 0xF01696A418381024
void _SET_LIGHT_AREA_WIDTH(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506880",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_LIGHT_AREA_WIDTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (light,float) -> FUN_1445124f0: same light entry +0x5c, dirty +0x81; set to 1.0 with 0x96E1 for light types 2 and 3"
}
```
