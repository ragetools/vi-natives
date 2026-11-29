---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_CONTENT_LOCATION_ENABLED

```c
// 0x480014E54CD33903
void _SET_CONTENT_LOCATION_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6C10",
 "calls": 250,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_CONTENT_LOCATION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: kept: 0x140410be0(id,bool,2,1,1) -> 0x1417b0df0 toggles flag 0 and links the entry in manager 0x149e24fe0; scripts if(!ABB2(a)) 4800(a,1); sorts before C42E and _SET_DOOR_FLAG; placeholder noun"
}
```
