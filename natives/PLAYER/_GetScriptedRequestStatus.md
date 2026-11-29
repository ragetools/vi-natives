---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_SCRIPTED_REQUEST_STATUS

```c
// 0xDAE6089FC1D93D22
unsigned int _GET_SCRIPTED_REQUEST_STATUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501CF0",
 "calls": 37,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_SCRIPTED_REQUEST_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: handle -> u32 via FUN_145a12400 (Ghidra I/O error on every read, callee not seen); scripts store the handle in a struct field, check 0xEA6D46237CA963C7(ped, handle) first, treat results 1 and 2 as finished and then clear the handle"
}
```
