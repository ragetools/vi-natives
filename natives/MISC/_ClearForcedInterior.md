---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_FORCED_INTERIOR

```c
// 0x8CD770D90B402AE8
void _CLEAR_FORCED_INTERIOR(Any p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445C8B0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_FORCED_INTERIOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (2 args): the handler is an empty stub (lock, unlock, nothing else); called with interior pinning natives (PIN_INTERIOR_IN_MEMORY, IS_INTERIOR_READY) and the literal 1; the name rests on the bracket only"
}
```
