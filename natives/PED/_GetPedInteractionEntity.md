---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_INTERACTION_ENTITY

```c
// 0x277BE279758C4C86
Entity _GET_PED_INTERACTION_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0BF10",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "PED::_GET_PED_INTERACTION_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> entity: 14300a000 checks ped flag +0x15 & 0x40, finds task 0x44 in 144da10f0 +0x660 and returns its entity (vfunc +0x4d8) as a handle (1402a6520); scripts hide and show it with the ped (SET_ENTITY_VISIBLE)"
}
```
