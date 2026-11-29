---
ns: PED
confidence: rage.tools estimate low
---
## _PED_BROADCAST_EVENT

```c
// 0xAEAA97FF9C8439D2
void _PED_BROADCAST_EVENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD2E60",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_PED_BROADCAST_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> component FUN_144e6ea40, FUN_140437e10(obj, value or 0x200000000, 0); scripts call it with forward vector and blackboard floats around; noun is a guess"
}
```
