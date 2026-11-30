---
ns: PED
aliases: ["_SET_PED_MELEE_UNARMED_ONLY"]
confidence: rage.tools estimate low
---
## _SET_PED_MELEE_ONLY

```c
// 0x00B9ADCF9CDA1D8F
void _SET_PED_MELEE_ONLY(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9D90",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MELEE_ONLY",
 "estimate_confidence": "low",
 "estimate_evidence": "Melee component (shared with _SET_PED_BRAWLING_STYLE): true creates it and sets +0x10da9 bit 2 and dirty 0x10, false clears. Only call: right after TASK_MELEE on the same ped with 1."
}
```
