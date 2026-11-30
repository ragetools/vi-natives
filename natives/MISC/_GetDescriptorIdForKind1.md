---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DESCRIPTOR_ID_FOR_KIND_1

```c
// 0x3B398BDA3DAECA3B
Any _GET_DESCRIPTOR_ID_FOR_KIND_1(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD15D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_DESCRIPTOR_ID_FOR_KIND_1",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: the handler returns its argument unchanged, like 0x54FB; shared.cs uses it for kind 1 records of the same struct (f_10 = X(f_C)). Name rests only on the pairing."
}
```
