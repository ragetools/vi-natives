---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_SENSES_PROFILE

```c
// 0x48726646BBCF10AC
void _RESET_PED_SENSES_PROFILE(Ped p0);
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
 "estimate_evidence": "(ped) -> 144be4370: perception component 142d9eb10(comp,0) clears profile hash +0x15c (set by 0x98BD55FC51470162) and rebuilds component 0xB; called right after 0xF83F on the same peds"
}
```
