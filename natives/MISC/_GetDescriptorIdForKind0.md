---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DESCRIPTOR_ID_FOR_KIND_0

```c
// 0x54FBFE5B2B6420E1
unsigned int _GET_DESCRIPTOR_ID_FOR_KIND_0(int p0);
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
 "estimate_evidence": "confidence:low: (int) -> same int: the handler returns its argument unchanged; scripts store f_10 = X(f_C) with it when the record kind p2 is 0, with 0x3B39 when it is 1; no engine call to name it from"
}
```
