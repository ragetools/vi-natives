---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_IS_PED_SPOTTED_BY_LAW

```c
// 0xEF280E0ED5DFF234
BOOL _GET_IS_PED_SPOTTED_BY_LAW(Ped p0, int p1);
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
 "estimate_evidence": "(ped, jurisdiction) -> bool: ped law component 14053c150, law record 140081740 -> incident flag +0xb26e bit 2, else further law checks. Exact predicate is a guess."
}
```
