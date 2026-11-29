---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_INVESTIGATION_PROFILE

```c
// 0xB1F8CF64CD9B6CBB
void _RESET_PED_INVESTIGATION_PROFILE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4EA0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_INVESTIGATION_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144be4410: perception component 0x40 142d9eb50(comp, 0) clears hash +0x160 and rebuilds component 0xB (14136b7b0); +0x160 is what 0xA2EC (wave 3 _SET_PED_INVESTIGATION_PROFILE, SET_PED_I..) sets; sorts before _RESET_PED_PERCEPTION_PROFILE (0xF83F, +0x158) as I < P; profile word inherited"
}
```
