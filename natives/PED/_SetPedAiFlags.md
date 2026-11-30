---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_AI_FLAGS

```c
// 0x8D4C9CA7B13B15D0
void _SET_PED_AI_FLAGS(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7940",
 "calls": 77,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_AI_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "ORs the int into byte +0x1bd5 of ped combat component (0x1452da260); scripts pass 1, 2, 4 or 0 right after SET_PED_DEFENSIVE_AREA_VOLUME / defensive sphere setup. Flag set not identified."
}
```
