---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_TYPE_OF_LOCATION_BLIP

```c
// 0xF3D1E646C85D1103
unsigned int _GET_TYPE_OF_LOCATION_BLIP(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3380",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_TYPE_OF_LOCATION_BLIP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash) -> enum: thunk_FUN_142f69460 = location record (FUN_142f04fe0) +8 definition -> +0x10 -> FUN_144fbfb60; results compared with 1 and 3; co-used with _BLIP_ADD_FOR_STYLE/SET_BLIP_SPRITE; meaning unresolved"
}
```
