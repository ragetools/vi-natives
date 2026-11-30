---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_GET_ALL_ACTIVE

```c
// 0x8358A8449AB90357
int _CONDITION_GET_ALL_ACTIVE(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF700",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_GET_ALL_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resizes the script array to the active count 0x149df7a2c and copies every non-empty hash of set 0x149df7a28/30 into it, returns the count; regions.cs foreach-switches over the hashes."
}
```
