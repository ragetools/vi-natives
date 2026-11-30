---
ns: PED
aliases: ["_RESET_PED_INJURY_LEVEL"]
confidence: rage.tools estimate low
---
## _RESET_PED_MAX_INJURY_LEVEL

```c
// 0xB81803F7C1D71069
void _RESET_PED_MAX_INJURY_LEVEL(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4F80",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_MAX_INJURY_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped) -> 142b841a0(ped,0) -> 144bbd250: sets component 0x15 level +0xb0 to 0 (the field 0xFACA, SET_PED_MAX_[H..M] bracket, sets 0..6) and refreshes entries; called with 0x2DBA/0x82BB before restoring health"
}
```
