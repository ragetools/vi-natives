---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_HASH_REQUEST_ACTIVE

```c
// 0x53E6F24E5FE3AEE7
BOOL _IS_HASH_REQUEST_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8BC50",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_HASH_REQUEST_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> entry found in the hash map of the singleton shared with SET_SNOW and its +0x48 pointer set; scripts wait on it, then release the same hash with 0x3CFD in cleanup (introcs anim scene)"
}
```
