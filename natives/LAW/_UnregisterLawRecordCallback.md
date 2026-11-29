---
ns: LAW
confidence: rage.tools estimate low
---
## _UNREGISTER_LAW_RECORD_CALLBACK

```c
// 0xC97EB5637561E5B9
void _UNREGISTER_LAW_RECORD_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1B540",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_UNREGISTER_LAW_RECORD_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (delegate): 143c1b5f0 -> 142b40870(0, delegate) removes the callback 0xCF65 added to list 0 (same delegate func_02B5A8 in shared.cs); 0x931F is the list-1 twin"
}
```
