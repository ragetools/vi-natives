---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ENTRIES_OF_LOCATION

```c
// 0xE903678CC2989C3D
Any _GET_ENTRIES_OF_LOCATION(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1D20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_ENTRIES_OF_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ({location, sub}) -> array: FUN_142f6aa50 record, builds an array of script type 0xFB9ED3D410EDB0D9 from its 0x28-byte list (+4 count, +8 data, value +0x20); callers pass p1->f_88 (the location 0xF14D tests); noun a guess"
}
```
