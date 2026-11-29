---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_MAX_BASE_HEALTH

```c
// 0xD02624B2F79FC723
int _GET_PED_MAX_BASE_HEALTH(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD240",
 "calls": 23,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_MAX_BASE_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> (int) float at damage component (FUN_144db7b80) +0x20 -> +0x68 -> +0x34, beside max health at +0x38 (GET_PED_MAX_HEALTH, FUN_1450dbef0); scripts SET_ENTITY_HEALTH(ped, X*1.25) and X/4; noun guessed"
}
```
