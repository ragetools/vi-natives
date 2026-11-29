---
ns: STREAMING
confidence: rage.tools estimate low
---
## _RELEASE_IPL_HASH

```c
// 0x7B6347106A32EFAD
void _RELEASE_IPL_HASH(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04469C00",
 "calls": 24,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_RELEASE_IPL_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: thunk 1423d75b0 -> 1423d72a0(hash64, 2): the IPL request-state queue that REQUEST_IPL_HASH writes with 0 and REMOVE_IPL_HASH with 3; 64-bit hashes like REQUEST_IPL_HASH; meaning of state 2 not read; named bracket is inverted (SET_SCRIPT_WITH_NAME_HASH_AS_NO_LONGER_NEEDED misplaced), sorts before REMOVE_ANIM_DICT"
}
```
