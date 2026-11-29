---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_TERRITORY_ACTIVE

```c
// 0x8B744E64C8395EDC
void _SET_TERRITORY_ACTIVE(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16490",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_TERRITORY_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, BOOL) -> 142afb630: when byte +0x90 (getter 142afb6a0, no other native) differs, stores it and posts event 14270b370 with the BOOL to DAT_14ab7f658; sorts after _SET_TASK_OF_COMPOUND_COMPLETED and before C9A1 / SET_TIMECYCLE_MODIFIER, so SET_TE..SET_TI; TERRITORY as in the first pass"
}
```
