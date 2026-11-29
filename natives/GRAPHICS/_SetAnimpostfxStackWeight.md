---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_STACK_WEIGHT

```c
// 0x547E6D1C1BBD6D88
void _SET_ANIMPOSTFX_STACK_WEIGHT(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C126B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_STACK_WEIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (postfx hash, index, float) -> FUN_143c28600 acts only when 0<=value<=1; smugglerdeliverymission lerps the value each frame and passes index 0 with a hash global, beside timecycle modifier calls; sibling of E923 (index + float), placed after it by address"
}
```
