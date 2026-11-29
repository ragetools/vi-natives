---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_CLEANUP_SCOPE_ENTITIES

```c
// 0x83B0DF0FFCBE9C28
void _TAG_CLEANUP_SCOPE_ENTITIES(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04465EA0",
 "calls": 878,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14591dca0 -> 141c333b0: flags[6] = 1 then 142a19690, no filter; mode 1 workers 142a00f00/1429fa0f0 (state 2, job type 3) on an active scope; scripts call ACTIVATE(scope, zeros) then this with zeros then 0xD5CD then FLUSH, and func_00E2B7 passes all types = p2; the verb rests on the zero-flag use; unchanged"
}
```
