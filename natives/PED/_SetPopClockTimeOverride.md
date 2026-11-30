---
ns: PED
confidence: rage.tools estimate low
---
## _SET_POP_CLOCK_TIME_OVERRIDE

```c
// 0x30C5016110C16335
void _SET_POP_CLOCK_TIME_OVERRIDE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDB220",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_POP_CLOCK_TIME_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "Validates h/m/s like SET_CLOCK_TIME and stores them in a global time override with an enable flag (FUN_143b6c6c0). Both calls pass 20,0,0 next to _SET_POP_CONTROL_SPHERE in club scripts."
}
```
