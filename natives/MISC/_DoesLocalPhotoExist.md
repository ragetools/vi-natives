---
ns: MISC
confidence: rage.tools estimate low
---
## _DOES_LOCAL_PHOTO_EXIST

```c
// 0xE93AD17DEBD1246F
BOOL _DOES_LOCAL_PHOTO_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C077B0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_DOES_LOCAL_PHOTO_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "id > 0 searched linearly in list DAT_1478cce70 (count 1478cdb80), the list kept by the 1428bd..1428c0 photo helpers; scripts drop entries whose id fails this check"
}
```
