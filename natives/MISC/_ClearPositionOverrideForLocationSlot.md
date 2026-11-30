---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_POSITION_OVERRIDE_FOR_LOCATION_SLOT

```c
// 0xEBBF995F42C62BAA
void _CLEAR_POSITION_OVERRIDE_FOR_LOCATION_SLOT(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE530",
 "calls": 32,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_POSITION_OVERRIDE_FOR_LOCATION_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea730 splits the packed {location hash, slot} cell and calls 141bf32b0 with a zero vector, which removes that (hash, slot) entry from the override list 0x149e253b0 of the content-location manager."
}
```
