---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_SEARCH_STATE

```c
// 0x8D4CF3094A393F5F
int _GET_PED_SEARCH_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCD780",
 "calls": 55,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_SEARCH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> int +0x158 of component FUN_144ef6110 (values 0..12, scripts test 2,5,8,11); 0x21C0E8FEBFE08354 reads +0x128 of the same component and 0xD2089D29DD0ED348 +0x168; used in raid/gang scripts with IS_PED_IN_COMBAT; search is a guess"
}
```
