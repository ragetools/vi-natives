---
ns: MISC
confidence: rage.tools estimate low
---
## _REGISTER_SAVE_DATA_CALLBACKS

```c
// 0x10440F8E0FE74B32
void _REGISTER_SAVE_DATA_CALLBACKS(Any p0, Any* p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x0450B390",
 "calls": 110,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MISC::_REGISTER_SAVE_DATA_CALLBACKS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (getter delegate, setter delegate, int 3/4/5/7, Type) FUN_1417b6800 registers both in DAT_147bc4720 or each entry of DAT_147bc4780; sits in the 0x450ae80..0x450b7c0 run whose UI_PROMPT listing-guess names are themselves out of order, so the position gives no word; save role inferred"
}
```
