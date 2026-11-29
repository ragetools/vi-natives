---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _MODIFY_GLOBAL_EFFECT_STRENGTH_TO_ZERO

```c
// 0x188CF7D85F250922
void _MODIFY_GLOBAL_EFFECT_STRENGTH_TO_ZERO(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0F6B0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_MODIFY_GLOBAL_EFFECT_STRENGTH_TO_ZERO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int ms): thunk 1425e6a30 = 1425e6a00(0.0, ms): same as 0x54BD with target 0; scripts pass 10000; must sort before 0x54BD"
}
```
