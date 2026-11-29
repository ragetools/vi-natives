---
ns: PED
confidence: rage.tools estimate low
---
## _UNREGISTER_ENTITY_WITH_PED

```c
// 0xF2BC1ABE7FE3E12A
void _UNREGISTER_ENTITY_WITH_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDC930",
 "calls": 230,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_UNREGISTER_ENTITY_WITH_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity): FUN_145bf56f0 finds the entity in the list 5EBF fills (+0x194/+0x198 of component FUN_144ef6280), releases the ref and compacts; what the list is for is unknown, nothing new"
}
```
