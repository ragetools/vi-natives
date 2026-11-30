---
ns: PED
aliases: ["_GET_PED_DEFENSE_FOR_BODY_PART"]
confidence: rage.tools estimate low
---
## _GET_PED_DEFAULT_MINIMUM_RANGE

```c
// 0x5F561C8939A0B416
float _GET_PED_DEFAULT_MINIMUM_RANGE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC3B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_DEFAULT_MINIMUM_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, int) -> float looked up per ped item list in the hash table 0x147bdcfe8 keyed by the int, default -1.0; scripts compare it with 0xF377EDDFD1720842 for the same (ped, 1). Noun is a guess."
}
```
