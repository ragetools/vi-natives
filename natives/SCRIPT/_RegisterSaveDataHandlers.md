---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _REGISTER_SAVE_DATA_HANDLERS

```c
// 0x4EA87858C27B335A
void _REGISTER_SAVE_DATA_HANDLERS(Any p0, Any* p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x0450B510",
 "calls": 22,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_SAVE_DATA_HANDLERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delegate, delegate, category, Type) -> FUN_1420f4840 -> FUN_1417b67b0(d1, d2, category, type, flag 0); _REGISTER_SAVE_DATA_CALLBACKS (0x10440F8E, rva 0x450b390) is the same call with flag 1 (FUN_1417b6790); FUN_1417b6800 hands both delegates to the save registry DAT_147bc4780 / DAT_147bc4720; delegates are headerdata methods of a fresh struct; what flag 0 changes is unknown; sorts"
}
```
