---
ns: PED
confidence: rage.tools estimate low
---
## _DOES_PED_MATCH_OUTFIT_CONDITION

```c
// 0x96E960A6566F49B5
BOOL _DOES_PED_MATCH_OUTFIT_CONDITION(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E83DB0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_DOES_PED_MATCH_OUTFIT_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves ped, binary-searches the 0x30-byte outfit condition table 0x14ab569e0 for the hash and checks the ped appearance against it (perschar peds forward to 0x99AD1AF85893C271's path); scripts test 0x434FA23F/0x9D84E0AF"
}
```
