---
ns: MISC
confidence: rage.tools estimate low
---
## _RESTORE_TERRITORY_STATE_FROM_PRESET

```c
// 0x45A95ACAA3489E76
BOOL _RESTORE_TERRITORY_STATE_FROM_PRESET(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C12090",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_RESTORE_TERRITORY_STATE_FROM_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, hash) -> BOOL: thunk 142afad30 finds (compound, hash) in the 0x50-byte table DAT_147bd1c70 (count DAT_147bd1c6c, 142afacf0) and copies its fields into the compound record (142af9690) +8..+0x78; returns whether found; preset meaning guessed"
}
```
