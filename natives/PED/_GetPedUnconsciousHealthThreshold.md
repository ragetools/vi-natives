---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_UNCONSCIOUS_HEALTH_THRESHOLD

```c
// 0x086F818A033CB95F
float _GET_PED_UNCONSCIOUS_HEALTH_THRESHOLD(Entity p0);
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
 "estimate": "PED::_GET_PED_UNCONSCIOUS_HEALTH_THRESHOLD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> decision-maker component FUN_144fdf400 float +0x5f14; 0x25E96F6F9C85BA19 returns health (FUN_140a78f00, health component) minus this field, so it is a health threshold; which state it gates is a guess"
}
```
