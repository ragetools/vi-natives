---
ns: PED
aliases: ["_UPDATE_PED_WOUND_EFFECT"]
confidence: rage.tools estimate low
---
## _UNSET_PED_GLOW_INTENSITY

```c
// 0x726EE0B6994E3488
void _UNSET_PED_GLOW_INTENSITY(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDCA80",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_UNSET_PED_GLOW_INTENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float 0..1): FUN_144bdd960 calls FUN_141746af0 (not decompiled) then FUN_142b83a60(id, value>0) sets bit 21 of +0x1c on FUN_144ef6280's record; one call with 0.5 (sexrobots); bracket _UNRESERVE_AMBIENT_PEDS < x < 0xCFAD (_UPDATE_ENTITY_KNOWLEDGE_FOR_PED low); name a guess"
}
```
