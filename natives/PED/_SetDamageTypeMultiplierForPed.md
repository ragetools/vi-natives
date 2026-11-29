---
ns: PED
confidence: rage.tools estimate low
---
## _SET_DAMAGE_TYPE_MULTIPLIER_FOR_PED

```c
// 0x3E81CFC1C0233E07
void _SET_DAMAGE_TYPE_MULTIPLIER_FOR_PED(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD62E0",
 "calls": 184,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DAMAGE_TYPE_MULTIPLIER_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type, float): FUN_143ba44c0 writes entry[type]+0xe4 of the same 19-entry array as BB57 (0.75f, 1f, 10f); follows BB57 in the handler order as the names do; damage type still a guess"
}
```
