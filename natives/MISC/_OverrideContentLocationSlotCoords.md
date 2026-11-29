---
ns: MISC
confidence: rage.tools estimate low
---
## _OVERRIDE_CONTENT_LOCATION_SLOT_COORDS

```c
// 0xD888AA4834E08439
void _OVERRIDE_CONTENT_LOCATION_SLOT_COORDS(Any p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD4D20",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_OVERRIDE_CONTENT_LOCATION_SLOT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: {location hash, slot} + Vector3 -> FUN_141bf32b0 on the DAT_149e25070 location table: stores a per-(location, slot) position in DAT_149e253ac/b0 (32-byte entries), a zero vector removes it and re-applies the slot via FUN_141b23390; scripts pass world coords or bone positions; placeholder noun; O sorts after _LOAD_CAMERA_DATA_DICT"
}
```
