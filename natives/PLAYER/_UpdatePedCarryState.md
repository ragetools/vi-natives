---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UPDATE_PED_CARRY_STATE

```c
// 0xF707E2C0E9A5A84B
void _UPDATE_PED_CARRY_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0450AAF0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_UPDATE_PED_CARRY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed) -> FUN_14450d130 -> FUN_1428057e0(ped, DAT_14ab56e38, 1): forces an update of the ped's component set; coastguardsnifferdog calls it after SET_PED_CONFIG_FLAG(772) and 0xA57AD1B55EB4E1D8(ped, 32), near _SET_ENTITY_CARRYING_FLAG; word from the model estimate"
}
```
