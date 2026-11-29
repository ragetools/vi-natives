---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_IS_ENTITY_READY

```c
// 0x6E175F50E7EE34E6
BOOL _SYNC_IS_ENTITY_READY(Any* p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465800",
 "calls": 46,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_IS_ENTITY_READY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&16-byte handle, &out) -> 14101c3a0 (not decompiled) returns bool; scripts call it on structs (&local, &p0->f_2B0); placeholder"
}
```
