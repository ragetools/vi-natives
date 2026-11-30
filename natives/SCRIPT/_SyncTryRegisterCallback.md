---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_TRY_REGISTER_CALLBACK

```c
// 0x37CE04C68AA1A8A0
void _SYNC_TRY_REGISTER_CALLBACK(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04465A10",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_SYNC_TRY_REGISTER_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "14447acb0 forwards the delegate with global 147453b90 to a shared helper; one call site registers this.func_X right after 0x8A1A5522. Effect barely visible; placeholder."
}
```
