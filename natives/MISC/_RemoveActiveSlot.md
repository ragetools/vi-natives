---
ns: MISC
aliases: ["_REMOVE_ALL_RACE_CHECKPOINTS"]
confidence: rage.tools estimate low
---
## _REMOVE_ACTIVE_SLOT

```c
// 0x4D28C916FF0C513B
BOOL _REMOVE_ACTIVE_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C10930",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_REMOVE_ACTIVE_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "(slot) -> BOOL: checks a manager (142d0f6c0) then resets slot state (+0x38 = 0) via 142d0f610; race scripts (vehicleracing, dronerace, stuntpromotertrials) clear slots 1..4 at cleanup; noun a guess."
}
```
