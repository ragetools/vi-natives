---
ns: SCRIPT
aliases: ["_REGISTER_SAVE_DATA_HANDLERS"]
confidence: rage.tools estimate low
---
## _REGISTER_SAVE_DATA_WRAPPED

```c
// 0x4EA87858C27B335A
void _REGISTER_SAVE_DATA_WRAPPED(Any p0, Any p1, int p2, Any* p3);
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
 "estimate": "SCRIPT::_REGISTER_SAVE_DATA_WRAPPED",
 "estimate_confidence": "low",
 "estimate_evidence": "same registry call as 0x1044 through 1420f4840 (flag differs); scripts always pass delegates bound to a helper object wrapping two script functions, with types like PartnerTextingSaveData"
}
```
