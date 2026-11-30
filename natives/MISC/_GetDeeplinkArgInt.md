---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEEPLINK_ARG_INT

```c
// 0x382121B2748F00E4
BOOL _GET_DEEPLINK_ARG_INT(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1460",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DEEPLINK_ARG_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "Same argument store as 0x9887; 142930410 converts the text through 14221f4c0 to a 4-byte int written to *out; returns found. shared.cs tries it right after the presence check 0x2CA5AF396475846F."
}
```
