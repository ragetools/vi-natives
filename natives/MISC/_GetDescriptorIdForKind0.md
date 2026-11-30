---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DESCRIPTOR_ID_FOR_KIND_0

```c
// 0x54FBFE5B2B6420E1
Any _GET_DESCRIPTOR_ID_FOR_KIND_0(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD1580",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_DESCRIPTOR_ID_FOR_KIND_0",
 "estimate_confidence": "low",
 "estimate_evidence": "Stub: the handler returns its argument unchanged (identity cast). shared.cs stores f_10 = X(f_C) when the record kind is 0 and uses 0x3B39 for kind 1; name rests only on that pairing."
}
```
