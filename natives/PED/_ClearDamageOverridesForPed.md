---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_DAMAGE_OVERRIDES_FOR_PED

```c
// 0x7C2F08A9C0A19B60
void _CLEAR_DAMAGE_OVERRIDES_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC78C0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_DAMAGE_OVERRIDES_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): physics component slot 0x38 (the one ragdoll/in-air natives read) clears bit 4 of byte +0x10; scripts call it after SET_PED_CAN_RAGDOLL and beside melee/target action-flag clears and proofs setup"
}
```
