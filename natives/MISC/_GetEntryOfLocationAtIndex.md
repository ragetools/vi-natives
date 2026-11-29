---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ENTRY_OF_LOCATION_AT_INDEX

```c
// 0xFA14CE15C4BEBA70
int _GET_ENTRY_OF_LOCATION_AT_INDEX(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1DE0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ENTRY_OF_LOCATION_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location, index) -> int: FUN_142f696c0 returns location +0x30[index] when index < +0x2c; activityhub loops the index over a count and compares with a hash; bracket after 0xE903/0xAB05 and before GET_GAMEPLAY_CAM_COORD"
}
```
