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
 "estimate_evidence": "stores target strength DAT_147658390 and per-ms rate (target - current DAT_147658394)/duration, stepped each frame; script passes (1.0, 10000) after creating a script area"
}
```
