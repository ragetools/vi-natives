---
ns: PED
confidence: rage.tools estimate low
---
## _REQUEST_BEHAVIOUR_FLAG_ON_PED

```c
// 0x568CC7DB2DA2B00B
void _REQUEST_BEHAVIOUR_FLAG_ON_PED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2220",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_REQUEST_BEHAVIOUR_FLAG_ON_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f1ee0(ped, bool) -> FUN_1411b96e0(id, 5, bool): ped component FUN_144fa1860 bitset +0x1550 bit 5 set (and the +0x1558 bit cleared) or cleared, atomically; worldevents passes 0 on cleanup, native.cs wraps it with 1; sorts _REMOVE_TASK_CARRIABLE..REQUEST_C*"
}
```
