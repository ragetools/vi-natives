---
ns: PED
confidence: rage.tools estimate low
---
## _RESET_PED_INJURY_STATE

```c
// 0x82BB5D1CB8C31D00
void _RESET_PED_INJURY_STATE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4E30",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_RESET_PED_INJURY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144be4440 -> 142b84170: component 0x15 +0x20 144bbd270 sets +0xb0 = 0, +0xb4 = 6 and reapplies (144bbd090); scripts call it with 0x2DBA and 0xB818 just before SET_ENTITY_HEALTH(max) as a full heal; between RESET_PED_DRUNKNESS and RESET_PED_INVESTIGATION_PROFILE (INJ < INV)"
}
```
