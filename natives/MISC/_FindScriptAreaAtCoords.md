---
ns: MISC
confidence: rage.tools estimate low
---
## _FIND_SCRIPT_AREA_AT_COORDS

```c
// 0xD502D51366AA74F3
unsigned int _FIND_SCRIPT_AREA_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E84240",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_FIND_SCRIPT_AREA_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1420a1960: world query at Vector3 (14ab77238, mask 0x400/type 0x6d) returns result+0x14 (script area id slot per MAPS); result fed to 0x729BF23D/0x7924F9AB which walk a HashString cycle; sorts before FIRE_SINGLE_BULLET_* (the SHOOT_SINGLE_BULLET_* names before FIRE_SINGLE_BULLET cannot sort there)"
}
```
