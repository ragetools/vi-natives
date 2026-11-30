---
ns: PED
aliases: ["_CLEAR_PED_WEAR_AND_TEAR_BY_ZONE"]
confidence: rage.tools estimate low
---
## _CLEAR_PED_WEAR_DECALS_BY_ZONE

```c
// 0xFDF5C2281251A7EC
void _CLEAR_PED_WEAR_DECALS_BY_ZONE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC85D0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_WEAR_DECALS_BY_ZONE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, zone): same decal clear as 0x778E with 'ALL' and type mask 1; grooming/outfit scripts call it per zone (5, 8, 17)"
}
```
