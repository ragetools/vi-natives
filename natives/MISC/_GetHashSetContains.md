---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_HASH_SET_CONTAINS

```c
// 0x47B44F3D493AC37E
BOOL _GET_HASH_SET_CONTAINS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD20F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_HASH_SET_CONTAINS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: FUN_1402f4220 tests the hash in set DAT_149e2539c/253a0 (beside the location table); scripts read 0x9559B6BD/0xBD25851A then set them with 0x6DA2FD9E44C7B556(hash, 1); bracket _GET_HASH_OF_LOCATION_TYPE.._GET_HOURS_FROM_SECONDS"
}
```
