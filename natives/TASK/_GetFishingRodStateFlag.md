---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_FISHING_ROD_STATE_FLAG

```c
// 0xE18BBEDBDDCB13CC
BOOL _GET_FISHING_ROD_STATE_FLAG(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A831D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "TASK::_GET_FISHING_ROD_STATE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "Same rod resolver 144ab2530 and component entry 0xF8C4FCF4 as 0xE0F77EF5; returns bit 3 of byte +0x29. One fishing story call site."
}
```
