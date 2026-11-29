---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_NUMBER_OF_TERRITORY_ACTIVITIES

```c
// 0x3AD0964A4EA29E71
unsigned int _GET_CURRENT_NUMBER_OF_TERRITORY_ACTIVITIES(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C09340",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_NUMBER_OF_TERRITORY_ACTIVITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> int: thunk 142afbea0 returns record +0x84 (142ace490), the word beside the active map's group count +0x80; scripts add it to the completed count (8FEF) to score compounds; bracket after _GET_CURRENT_NUMBER_OF_LOCAL_PHOTOS"
}
```
