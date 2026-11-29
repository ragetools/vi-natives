---
ns: DATABINDING
confidence: rage.tools estimate low
---
## _UNREGISTER_DATA_REQUEST

```c
// 0xEB1A870A7237E037
void _UNREGISTER_DATA_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CE410",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "DATABINDING::_UNREGISTER_DATA_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id): FUN_1444cec20 looks the id up in the hash map DAT_149e24948/950 (0x18-byte slots) and erases it (FUN_1444ce8a0); scripts call it on teardown with obj->f_8 right before _DATABINDING_UNREGISTER_OBJECT; what registers the id is not read"
}
```
