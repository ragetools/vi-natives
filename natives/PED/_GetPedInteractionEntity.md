---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_INTERACTION_ENTITY

```c
// 0x277BE279758C4C86
Entity _GET_PED_INTERACTION_ENTITY(Ped p0);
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
 "estimate_evidence": "Ped: checks flag +0x15 & 0x40, finds task 0x44 in the ped's task tree and returns that task's entity (vfunc +0x4d8) as a handle. Scripts toggle SET_ENTITY_VISIBLE on the ped and then on the returned entity."
}
```
