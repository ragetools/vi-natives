---
ns: PED
aliases: ["_UPDATE_PED_WOUND_EFFECT", "_UNSET_PED_GLOW_INTENSITY"]
confidence: rage.tools exe-ghidra-medium
---
## _UPDATE_BLEEDING_WOUND_EFFECT_ON_PED

```c
// 0x726EE0B6994E3488
void _UPDATE_BLEEDING_WOUND_EFFECT_ON_PED(Ped p0, float intensity);
```

## Parameters
* **p0**:
* **intensity**:

## Research
```json
{
 "rva": "0x04BDCA80",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_144bdd960: for 0..1, writes the value to +0x130 of the wound sub-object (code shared with _SET_BLEEDING_WOUND_EFFECT_ON_PED) and sets bit 21 of +0x1c when >0. Called with 0.5 right after _SET_BLEEDING_WOUND_EFFECT_ON_PED, and 0.",
 "estimate": "PED::_UNSET_PED_GLOW_INTENSITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,float 0..1): FUN_144bdd960 calls FUN_141746af0 (not decompiled) then FUN_142b83a60(id, value>0) sets bit 21 of +0x1c on FUN_144ef6280's record; one call with 0.5 (sexrobots); bracket _UNRESERVE_AMBIENT_PEDS < x < 0xCFAD (_UPDATE_ENTITY_KNOWLEDGE_FOR_PED low); name a guess"
}
```
