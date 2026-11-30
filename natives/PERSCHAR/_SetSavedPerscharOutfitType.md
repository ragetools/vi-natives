---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_SAVED_PERSCHAR_OUTFIT_TYPE

```c
// 0xF33E27C8D1F03DC0
void _SET_SAVED_PERSCHAR_OUTFIT_TYPE(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E915E0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_SAVED_PERSCHAR_OUTFIT_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "Same perschar/outfit lookup as 0x5DEA but writes entry+0x8; scripts reset it to 0 after re-requesting the outfit collection with _SET_HANDLE_OF_PERSCHAR_OUTFIT. Field meaning unknown."
}
```
