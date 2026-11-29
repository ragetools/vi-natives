---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_IS_PED_SPOTTED_BY_LAW

```c
// 0xEF280E0ED5DFF234
BOOL _GET_IS_PED_SPOTTED_BY_LAW(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E85F00",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "LAW::_GET_IS_PED_SPOTTED_BY_LAW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, jurisdiction) -> bool: ped law component 14053c150, 141cc7a70: law record 140081740 -> incident 1452fb8a0 flag +0xb26e bit 2, else 141c8a130 checks, else 1410a9d40/1459810d0; which state bit 2 is (spotted, searching) is a guess"
}
```
