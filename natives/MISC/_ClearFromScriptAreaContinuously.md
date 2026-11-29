---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_FROM_SCRIPT_AREA_CONTINUOUSLY

```c
// 0x307E2A711E175731
void _CLEAR_FROM_SCRIPT_AREA_CONTINUOUSLY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445C9E0",
 "calls": 169,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_FROM_SCRIPT_AREA_CONTINUOUSLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (area, flags): FUN_1413975d0 is the script-area resolver (shipped _CREATE_SCRIPT_AREA / _DELETE_SCRIPT_AREA family); flags & 0x3ff == 0 removes the area's type-0x98 extension, else creates or updates it with the 10-bit flags; used beside _CLEAR_SCRIPT_AREA_OF_ENTITIES(area, 0x1241000); noun changed from VOLUME to SCRIPT_AREA to match the shipped area natives; what the extension doe"
}
```
