---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _GET_PED_MAX_BASE_HEALTH

```c
// 0xD02624B2F79FC723
int _GET_PED_MAX_BASE_HEALTH(Ped p0);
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
 "evidence": "(int) of float +0x34 in the damage component record beside max health +0x38 (GET_PED_MAX_HEALTH is next); scripts SET_ENTITY_HEALTH(ped, X*0.22) and compare GET_ENTITY_HEALTH with X*0.45/0.25.",
 "estimate": "PED::_GET_PED_MAX_BASE_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> (int) float at damage component (FUN_144db7b80) +0x20 -> +0x68 -> +0x34, beside max health at +0x38 (GET_PED_MAX_HEALTH, FUN_1450dbef0); scripts SET_ENTITY_HEALTH(ped, X*1.25) and X/4; noun guessed"
}
```
