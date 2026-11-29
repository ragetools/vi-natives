---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_DAMAGE_OVERRIDES_FOR_PED

```c
// 0x7C2F08A9C0A19B60
void _CLEAR_DAMAGE_OVERRIDES_FOR_PED(Entity p0);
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
 "estimate_evidence": "confidence:low: (ped) -> 144beec00: component slot 0x38 (1450f21c0, the physics one _IS_PED_LYING_ON_GROUND reads) clears bit 4 of byte +0x10; called among the melee/target action flag clears and after SET_PED_CAN_RAGDOLL(true); earlier estimate kept, effect unread"
}
```
