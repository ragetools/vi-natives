---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _GET_PERSCHAR_DISPLAY_NAME

```c
// 0xDA5A36CE85898F68
Any _GET_PERSCHAR_DISPLAY_NAME(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCDD30",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PERSCHAR::_GET_PERSCHAR_DISPLAY_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: perschar info hash -> FUN_144fcd1c0 record +0xb8 (64-bit text label); scripts pass it with _GET_PERSCHAR_NAME (+0x3c) to a message builder whose other callers pass 64-bit label constants; which label (+0xb0 is the other) is a guess"
}
```
