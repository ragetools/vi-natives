---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_AWAITING_DEEPLINK

```c
// 0x808588301E24E772
void _SET_AWAITING_DEEPLINK(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD63F0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_AWAITING_DEEPLINK",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes byte +0x10 of the singleton 0x147bb4f18 that 0x98CB releases and 0x3D57 reads; scripts only call it with 0 when 0x3D5707022479A126 is true."
}
```
