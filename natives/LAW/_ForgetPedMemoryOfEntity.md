---
ns: LAW
confidence: rage.tools estimate low
---
## _FORGET_PED_MEMORY_OF_ENTITY

```c
// 0x308436E3C5EA8917
void _FORGET_PED_MEMORY_OF_ENTITY(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E84870",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_FORGET_PED_MEMORY_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves two peds, takes the first ped's ECS component and walks its 0x180-byte memory records, clearing those about the second. robberbankjob calls it for every witness 920E collects with the player; another script on the perschar ped when wanted level is 0."
}
```
