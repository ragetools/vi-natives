---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_INVESTIGATION_PROFILE

```c
// 0xB1F8CF64CD9B6CBB
void _RESET_PED_INVESTIGATION_PROFILE(Ped p0);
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
 "estimate_evidence": "(ped) -> 144be4410: perception component 142d9eb50(comp,0) clears profile hash +0x160 (the slot 0xA2EC sets) and rebuilds component 0xB (14136b7b0); scripts call it when tearing down a ped's decision setup"
}
```
