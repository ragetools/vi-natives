---
ns: PED
aliases: ["_IMPAIRMENT_GET_PED_DRUNKNESS"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PED_DRUNKNESS

```c
// 0xB965429790489BBD
float _GET_PED_DRUNKNESS(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF050",
 "calls": 56,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> component slot 0x2d (shared with _GET_PED_DRUNK_LEVEL) +0xd50 or max of channel values; scripts compare it to 0.4 and decay it by 0.001 per frame; modpapi guide name, already used by the decompiled scripts",
 "estimate": "PED::_IMPAIRMENT_GET_PED_DRUNKNESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> float slot 10 of component FUN_1451585e0 (FUN_145158630), the slot _SET_PED_DRUNKNESS sets (FUN_14143f130 index 0xa); _GET_PED_DRUNKNESS is the plain name but the run here is HAS_PED_SHOT_RECENTLY..INSTANTLY_FILL_PED_POPULATION, so the prefix is a stand-in"
}
```
