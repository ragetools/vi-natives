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
 "estimate_evidence": "Looks up a 16-byte guid in map DAT_14a922c10 and, for outcome codes 12/13/14, bumps counters in 142b273b0 and applies the result; story scripts map their end state (e.g. 14) before calling; 0xB485 does the same by handle."
}
```
