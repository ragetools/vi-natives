---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_UNCONSCIOUS_THRESHOLD_MARGIN

```c
// 0x25E96F6F9C85BA19
float _GET_PED_UNCONSCIOUS_THRESHOLD_MARGIN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDB20",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_UNCONSCIOUS_THRESHOLD_MARGIN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_140a78f00(ped) (health, damage component +0x20) minus decision-maker +0x5f14 (the value 0x086F818A033CB95F returns); scripts compare with 50, 1, 0; sorts after 0x086F"
}
```
