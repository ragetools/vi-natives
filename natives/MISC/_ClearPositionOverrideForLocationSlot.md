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
 "estimate_evidence": "confidence:low: ({location hash, slot}): FUN_143cea730 calls FUN_141bf32b0(&id, slot, zero vec): with a zero vector it removes the (hash, slot) entry from override list DAT_149e253b0 (0x20 stride) and restores the slot's default position from the definition (+0x30, 0x20 stride) via FUN_141b23390; the setter path is 0xD888AA4834E08439 (FUN_141bf3280); bracket forces CLEAR_ after PED_COMBAT_STYLE, n"
}
```
