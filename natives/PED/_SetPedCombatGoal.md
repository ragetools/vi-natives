---
ns: PED
aliases: ["_SET_PED_COMBAT_CONFIG"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PED_COMBAT_GOAL

```c
// 0x8CC3E571D2F493D1
void _SET_PED_COMBAT_GOAL(Ped p0, int goal);
```

## Parameters
* **p0**:
* **goal**:

## Research
```json
{
 "rva": "0x03CD7B40",
 "calls": 90,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "looks the hash up in a definition map, checks it applies to the ped and stores it on combat component (+0x1be0); 0x36E7F7BD calls it then compares PED._GET_PED_COMBAT_GOAL(ped) with the same value.",
 "estimate": "PED::_SET_PED_COMBAT_CONFIG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, hash): FUN_140a0f4b0 looks the hash up in definition map DAT_149e40c58 (entry flag +0x1e0 bit 2), FUN_141511b60 stores it on component 0x2000f, null resets +0x1be0; getter twin 0xBF2AA3CD5056E70C sits between _GET_PED_COMBAT_ATTRIBUTE and GET_PED_COMBAT_MOVEMENT; scripts pass enum-boxed hashes; noun unknown, bracket SET_PED_COMBAT_BEHAVIOUR..SET_PED_COMBAT_INFO"
}
```
