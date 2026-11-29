---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_LOAD_PENDING

```c
// 0x573D03D9781CE434
BOOL _SYNC_LOAD_PENDING(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04465870",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_LOAD_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&out) -> bool; caller beside GET_HASH_OF_THIS_SCRIPT_NAME zeroes the output on false; placeholder ordered between x12's 0x6E17 and 0x921B"
}
```
