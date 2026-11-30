---
ns: STREAMING
confidence: rage.tools exe-ghidra-consensus-3
---
## _RELEASE_IPL_HASH

```c
// 0x7B6347106A32EFAD
void _RELEASE_IPL_HASH(Any iplHash);
```

## Parameters
* **iplHash**:

## Research
```json
{
 "rva": "0x04469C00",
 "calls": 24,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "64-bit hash pushed onto the IPL request-state queue (1423d72a0, shared with REQUEST_IPL_HASH/REMOVE_IPL_HASH) with state 2 (request uses 0, remove 3); scripts call it with IPL hashes next to REQUEST_IPL_HASH; exact verb unknown | third blind reading agrees: _RELEASE_IPL_HASH"
}
```
