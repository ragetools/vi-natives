---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _RECORD_INSTANCE_OUTCOME_BY_GUID

```c
// 0x0E0890576740DC77
void _RECORD_INSTANCE_OUTCOME_BY_GUID(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C920",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_RECORD_INSTANCE_OUTCOME_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, int) -> GUID map DAT_14a922c08 record +0x18 -> 145a90290(obj, value); scripts map their end state to 10/5/14/11 (or 14) before calling it; 0xB485 (next-but-one handler) stores an int the same way through a pool handle (145a901f0)"
}
```
