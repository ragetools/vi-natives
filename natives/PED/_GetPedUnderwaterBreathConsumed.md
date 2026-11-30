---
ns: PED
aliases: ["_GET_PED_UNCONSCIOUS_HEALTH_THRESHOLD"]
confidence: rage.tools estimate low
---
## _GET_PED_UNDERWATER_BREATH_CONSUMED

```c
// 0x086F818A033CB95F
float _GET_PED_UNDERWATER_BREATH_CONSUMED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDAA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_UNDERWATER_BREATH_CONSUMED",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns float +0x5f14 of ped component 0x1a; 0x25E96F6F9C85BA19 returns health minus this field, so it is a health threshold; script checks <= 0 before IS_PED_SWIMMING. Which threshold is a guess."
}
```
