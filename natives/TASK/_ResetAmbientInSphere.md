---
ns: TASK
confidence: rage.tools estimate low
---
## _RESET_AMBIENT_IN_SPHERE

```c
// 0x6BD9D020BE9E9B7C
void _RESET_AMBIENT_IN_SPHERE(Vector3 p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04461340",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_RESET_AMBIENT_IN_SPHERE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vector, float radius): builds a sphere shape (144ea6fe0, vtable 146719470) and runs 1433f4640(shape) then 14201e770(shape, 0), the same pair 0x2E7A runs on a volume; gunnut calls it at an object's coords (5.0) right after _SET_SCENARIO_GROUP_ENABLED_HASH(.., 0); what the pair does was not readable (Ghidra I/O); bracket REQUEST_THREAD_EXIT..ROPE_"
}
```
