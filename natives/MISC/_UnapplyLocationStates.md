---
ns: MISC
aliases: ["_UNLOCK_LOCATION_STATES"]
confidence: rage.tools estimate low
---
## _UNAPPLY_LOCATION_STATES

```c
// 0x9DBD999782D7B7F1
int _UNAPPLY_LOCATION_STATES(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD9950",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_UNAPPLY_LOCATION_STATES",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, hash array) -> 0: copies the array and calls 0x142f69970 on table 0x149e250b0, the table AF37 adds to (empty array resets); scripts call it on a stored hash with a HashString array, then clear it. Returns a constant 0."
}
```
