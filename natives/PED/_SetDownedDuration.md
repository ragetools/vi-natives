---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DOWNED_DURATION

```c
// 0xBF02DDDA499ADDB5
void _SET_DOWNED_DURATION(Ped p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD66E0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_DOWNED_DURATION",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes float +0x4D4 of the ped's injury component 0x15 (created on demand); scripts pass -1, 0.1, 3, 10 next to _SET_PED_INCAPACITATION_FLAGS and before killing the ped."
}
```
