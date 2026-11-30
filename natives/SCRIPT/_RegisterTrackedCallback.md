---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _REGISTER_TRACKED_CALLBACK

```c
// 0x1B4FFB599E891ED5
void _REGISTER_TRACKED_CALLBACK(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045051A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SCRIPT::_REGISTER_TRACKED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "Marks the script heap object then FUN_14196f1b0 appends {id, value, refcount, thread id +0x348, delegate} to table 0x147bc4e38; shared.cs calls it with a freshly built object id and a delegate."
}
```
