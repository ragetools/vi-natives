---
ns: MISC
confidence: rage.tools estimate low
---
## _RESET_CONTENT_LOCATION

```c
// 0x817B0652BB38D9C2
void _RESET_CONTENT_LOCATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD6060",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_RESET_CONTENT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the content location record in 0x149e25070 and re-evaluates it with FUN_140314900(mgr, loc, 0,0,0), the refresh _ADD_CONTENT_LOCATION_TAG ends with; introprison passes Hash(\"int_priso\")."
}
```
