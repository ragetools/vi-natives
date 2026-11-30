---
ns: PED
confidence: rage.tools estimate low
---
## _UPDATE_ENTITY_KNOWLEDGE_FOR_PED

```c
// 0xCFAD082CABF447A9
void _UPDATE_ENTITY_KNOWLEDGE_FOR_PED(Ped p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDCB10",
 "calls": 36,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_UPDATE_ENTITY_KNOWLEDGE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdd910: ped component 0xb and FUN_141289ca0(comp, entity,1,1,1,0), the targeting-knowledge update REGISTER_TARGET also uses. Scripts call it with the player ped, once right before REGISTER_TARGET."
}
```
