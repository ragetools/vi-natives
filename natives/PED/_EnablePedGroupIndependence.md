---
ns: PED
confidence: rage.tools estimate low
---
## _ENABLE_PED_GROUP_INDEPENDENCE

```c
// 0xAF4381759A6B481F
void _ENABLE_PED_GROUP_INDEPENDENCE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C07E90",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_ENABLE_PED_GROUP_INDEPENDENCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed) -> 143c34550: builds a membership key (144f92f10), finds the collection (1404df9f0) and removes the ped from its member list (1404dfa50 -> 144153660, count +0xc, items +0x10), then 1450422a0; one call, right after REMOVE_PED_FROM_GROUP; must sort ENABLE_ENTITYMASK..CBF6; wording a guess"
}
```
