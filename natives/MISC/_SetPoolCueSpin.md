---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_POOL_CUE_SPIN

```c
// 0xFBEE0B72DA4A38F0
void _SET_POOL_CUE_SPIN(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91170",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_POOL_CUE_SPIN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (pool table id, vec2) -> void: 143e95b30 stores the 2D value at +0xbd090 of the table (1439093a0) when it changed; the pool script resets it to (0, 0); spin is a guess from the zero reset"
}
```
