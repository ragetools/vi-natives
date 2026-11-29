---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_INJURY_LEVEL

```c
// 0xB81803F7C1D71069
void _RESET_PED_INJURY_LEVEL(Entity p0);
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
 "estimate": "PED::_RESET_PED_INJURY_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_142b841a0(ped, 0) -> FUN_144bbd250(component 0x15 +0x20, 0): sets the level at +0xb0 (capped by +0xb4) to 0; 0xFACA287A3CDA126B (ped, n < 7, between SET_PED_MAX_HEALTH and SET_PED_MAX_MOVE_BLEND_RATIO) sets it; the noun is a guess"
}
```
