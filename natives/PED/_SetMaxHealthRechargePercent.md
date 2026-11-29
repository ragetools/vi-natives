---
ns: PED
confidence: rage.tools estimate low
---
## _SET_MAX_HEALTH_RECHARGE_PERCENT

```c
// 0xDAF07979EB8FCFB3
void _SET_MAX_HEALTH_RECHARGE_PERCENT(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD7450",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_MAX_HEALTH_RECHARGE_PERCENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, float) -> 144be2830: 145b12b40 (141a61c00 ped record +0x20 +0x7C) +8 = float, then refreshes 142b83a90; story000 passes -1.0 with recharge 1.0 and 0.5 with recharge 2.0 beside _SET_HEALTH_RECHARGE_MULTIPLIER; name is the estimate's, sorts SET_M before 0xB51A"
}
```
