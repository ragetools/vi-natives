---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _WORLD_STATE_SCRIPT_CAN_REQUEST

```c
// 0x79E95F6C9DC103FC
BOOL _WORLD_STATE_SCRIPT_CAN_REQUEST(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CDA070",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_WORLD_STATE_SCRIPT_CAN_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, script hash) -> bool: same map lookup, FUN_1438043f0(obj, &script, 5, 0), the check AAFE runs before it writes"
}
```
