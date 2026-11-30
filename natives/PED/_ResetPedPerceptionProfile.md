---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_PERCEPTION_PROFILE

```c
// 0xF83F8C7E731618B1
void _RESET_PED_PERCEPTION_PROFILE(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD50D0",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_PERCEPTION_PROFILE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped) -> 145e8ee90: targeting component 144ef6280 141cc8460(comp,0) clears profile hash +0x158 (set by 0x6B61356A2F44E035) and rebuilds component 0xB; used before 0x98BD senses profile on animals"
}
```
