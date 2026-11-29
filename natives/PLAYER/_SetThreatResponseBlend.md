---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_THREAT_RESPONSE_BLEND

```c
// 0x57B35A271FB52BD2
void _SET_THREAT_RESPONSE_BLEND(Entity p0, float p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508DA0",
 "calls": 23,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_THREAT_RESPONSE_BLEND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped CPed, float, bool) -> FUN_14450fae0: ped component FUN_144ef6280 (the one _REGISTER_ENTITY_WITH_PED lists on) +0x17c = min(value, 1) or -1 when below -1, +0x180 = bool; scripts ramp it 0..1 by GET_FRAME_TIME*0.08 and reset with -1; same component as 0x30E8 (+0x174/+0x178); meaning unknown"
}
```
