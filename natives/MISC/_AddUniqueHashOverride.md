---
ns: MISC
aliases: ["ADD_VALID_VEHICLE_HIT_HASH"]
confidence: rage.tools estimate low
---
## _ADD_UNIQUE_HASH_OVERRIDE

```c
// 0x22FB932ECB86D078
void _ADD_UNIQUE_HASH_OVERRIDE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05140",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_ADD_UNIQUE_HASH_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, int): adds or updates the pair in a 4-entry global table at 0x14ab46908 (count at 0x14ab46928), ignoring it when full. One call (0x5AE78897, 0) in a cutscene. Name is only a shape fit."
}
```
