---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _TALLY_IS_COLLECTABLE_IN_GROUP

```c
// 0xC4D52EF90A2440C4
BOOL _TALLY_IS_COLLECTABLE_IN_GROUP(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04468980",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_TALLY_IS_COLLECTABLE_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, item hash) -> bool; 14446d700 searches the same +0x2c8 map record's hash array for the item; story000 tests an enum value against the five group hashes to find its group; pair of 0x526951D18539A63F, sorts after it"
}
```
