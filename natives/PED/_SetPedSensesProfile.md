---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_SENSES_PROFILE

```c
// 0x98BD55FC51470162
void _SET_PED_SENSES_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDA6B0",
 "calls": 45,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_SENSES_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): targeting component profile slot +0x15c (FUN_142d9eb10), same rebuild as 0x6B61/0xA2EC; literal 0xCEA1BCF0 on animals with TASK_ANIMAL_ALERTED/REGISTER_TARGET; bracket (0x5753.., SET_PED_SWEAT); profile kind guessed"
}
```
