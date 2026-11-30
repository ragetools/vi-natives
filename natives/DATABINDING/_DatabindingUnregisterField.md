---
ns: DATABINDING
aliases: ["_UNREGISTER_DATA_REQUEST"]
confidence: rage.tools estimate low
---
## _DATABINDING_UNREGISTER_FIELD

```c
// 0xEB1A870A7237E037
void _DATABINDING_UNREGISTER_FIELD(int p0);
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
 "estimate": "DATABINDING::_DATABINDING_UNREGISTER_FIELD",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444cec20 looks the id up in the hash map 0x149e24948/950 (0x18-byte slots) and erases it via FUN_1444ce8a0, shared only with _DATABINDING_UNREGISTER_OBJECT; scripts call it on teardown with obj.f_8 before unregistering the object."
}
```
