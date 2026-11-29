---
ns: PED
confidence: rage.tools estimate low
---
## _CALM_PED_TOWARDS_PED

```c
// 0x8453F121B238CB53
void _CALM_PED_TOWARDS_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC70B0",
 "calls": 138,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_CALM_PED_TOWARDS_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped A, ped B) -> FUN_1439a7f50 resets the +0x6A4 slot holding B to 0x1FFFF; inverse of 0xCB3636BCC4F7AAC1 (0x00D2F92BE706DCA6 between them); must sort before _CAN_PED_HEAR_TARGET_PED; model-estimate name, fits a removal poorly"
}
```
