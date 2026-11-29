---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_SENSES_PROFILE

```c
// 0x48726646BBCF10AC
void _RESET_PED_SENSES_PROFILE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5140",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_SENSES_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144be4370: perception component 142d9eb10(comp, 0) clears hash +0x15c and rebuilds component 0xB; +0x15c is what 0x98BD (wave 3 _SET_PED_SENSES_PROFILE, SET_PED_S..) sets; sorts after _RESET_PED_PERCEPTION_PROFILE (0xF83F) and before _RESET_PED_STAMINA, matching the setter's S"
}
```
