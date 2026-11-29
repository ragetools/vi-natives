---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_HIDDEN_FLAG_OF_LOCATION

```c
// 0xD1BBE23BA6FE756F
BOOL _GET_HIDDEN_FLAG_OF_LOCATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2150",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_HIDDEN_FLAG_OF_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location) -> bool: thunk 142f69120 returns bit 2 of location byte +0x10 (FUN_142f04fe0); setter 0x4B5929AFD4A6BC22 (location, bool); scripts skip a blip's location when set; flag meaning a guess"
}
```
