---
ns: LAW
aliases: ["_IS_TRESPASSING"]
confidence: rage.tools estimate low
---
## _IS_TRESPASSING_IN_ANY_AREA

```c
// 0xC5A271146D698CDF
BOOL _IS_TRESPASSING_IN_ANY_AREA(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD2410",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_IS_TRESPASSING_IN_ANY_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "Law component slot 0x10: for each kind in the mask (1,2,4) FUN_141523e40 scans all 0x1b10-byte zone records and takes the minimum level; true when it is 0. Scripts pass 7 for the player or a perschar ped. Sorts before its by-id twin 0x36BEC24606253710."
}
```
