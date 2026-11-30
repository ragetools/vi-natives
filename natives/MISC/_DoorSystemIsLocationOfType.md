---
ns: MISC
confidence: rage.tools estimate low
---
## _DOOR_SYSTEM_IS_LOCATION_OF_TYPE

```c
// 0xF14DCB878CEA7BD8
BOOL _DOOR_SYSTEM_IS_LOCATION_OF_TYPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD0310",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_DOOR_SYSTEM_IS_LOCATION_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the location up in table 0x149e25070 (FUN_142f04fe0) and scans its int list +0x14/+0x18 for the hash; scripts test types 0x63723981/0xB5A39DD3. Name kept for the DOOR_SYSTEM_GET_IS_PHYSICS_LOADED bound."
}
```
