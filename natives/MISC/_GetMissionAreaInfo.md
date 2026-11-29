---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_MISSION_AREA_INFO

```c
// 0x05F23D92E3E4FE8D
BOOL _GET_MISSION_AREA_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0BA30",
 "calls": 285,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_MISSION_AREA_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: DAT_147bd1b90 is the compound record table (MAPS, game word compound), so the id is a compound hash; bracket GET_MAX_NUMBER_OF_LOCAL_PHOTOS..GET_NUMBER_OF_FIRES_IN_RANGE rules out GET_COMPOUND_; noun not found"
}
```
