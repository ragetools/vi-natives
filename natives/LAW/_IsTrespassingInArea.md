---
ns: LAW
aliases: ["_IS_TARGET_PERCEIVED_BY_PED"]
confidence: rage.tools estimate low
---
## _IS_TRESPASSING_IN_AREA

```c
// 0x36BEC24606253710
BOOL _IS_TRESPASSING_IN_AREA(Ped p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BD2490",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "LAW::_IS_TRESPASSING_IN_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "Same law component and kind mask (1,2,4) as 0xC5A271146D698CDF, but FUN_1401141c0 looks up one zone record by id in the 0x1b10 hash map; true when a level is 0. Script loops over a list of ids with the player ped and mask 7."
}
```
