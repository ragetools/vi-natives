---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _MODIFY_GLOBAL_EFFECT_STRENGTH

```c
// 0x54BD042C5F2699A4
void _MODIFY_GLOBAL_EFFECT_STRENGTH(float p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0F700",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "GRAPHICS::_MODIFY_GLOBAL_EFFECT_STRENGTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float target, int ms): 1425e6a00 stores the target in DAT_147658390 and the rate (target - current DAT_147658394)/ms; 1425eeee0 steps the current value each frame and 140ffea20 writes target/current into the per-frame shader constants (+0x1c/+0x20); one call (1.0, 10000) after creating a script area; what the constant drives is unread"
}
```
