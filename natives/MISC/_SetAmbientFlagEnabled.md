---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_AMBIENT_FLAG_ENABLED

```c
// 0xAFC818779E5946F7
void _SET_AMBIENT_FLAG_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A4A0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_AMBIENT_FLAG_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "145a2e890: index < 7, system 0x37 (class 0xA6D9BAFA) bitset: clears the bit when true, sets it when false; scripts pass (5, 0) on entry and (5, 1) on exit. Subsystem unknown."
}
```
