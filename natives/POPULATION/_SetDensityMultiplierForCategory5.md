---
ns: POPULATION
confidence: rage.tools estimate low
---
## _SET_DENSITY_MULTIPLIER_FOR_CATEGORY_5

```c
// 0xF9FD66AF8509B6C3
void _SET_DENSITY_MULTIPLIER_FOR_CATEGORY_5(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD6400",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "POPULATION::_SET_DENSITY_MULTIPLIER_FOR_CATEGORY_5",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (float) -> 143b6e4c0(5, v): clamps 0..1 into 0x149274020[5]; 140076cb0 reads it (cat <= 6) to scale per-category counts (144ee53b0, max table 0x14927fa20) and treat <= 0 as disabled (144ed5050); worldevents density flag 0x800 with cats 3 and 4; category names unknown, true words must sort F9FD < 4B75 < 281F < 2FA6 < 68EF < 9949 (all SET_D.. before SET_DRIVER_ABILITY)"
}
```
