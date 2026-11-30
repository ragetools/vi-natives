---
ns: INTERIOR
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
 "estimate": "INTERIOR::_CLEAR_FORCED_INTERIOR",
 "estimate_confidence": "low",
 "estimate_evidence": "stub: the handler takes the script lock and does nothing else; scripts call it with an interior id and 1 beside PIN_INTERIOR_IN_MEMORY / IS_VALID_INTERIOR; noun from call sites only"
}
```
