---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_MELEE_RANGE

```c
// 0x70B54640DE6D2450
void _RESET_PED_MELEE_RANGE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4FF0",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_MELEE_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped) -> 144be43b0: melee component 144eda700 +0x10d9c = 0, dirty slot 0xb cleared; 0x3C237D14184A9CF6 (ped,float 15/30/50) sets it; scripts call it while clearing combat config flags"
}
```
