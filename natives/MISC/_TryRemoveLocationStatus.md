---
ns: MISC
aliases: ["_UNLOCK_POI_FOR_CHARACTER"]
confidence: rage.tools estimate low
---
## _TRY_REMOVE_LOCATION_STATUS

```c
// 0x05A39E4AC2EB3F37
BOOL _TRY_REMOVE_LOCATION_STATUS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92E70",
 "calls": 19,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_REMOVE_LOCATION_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "Removes entries for the id from map 0x1498F8030 (all statuses when 0, else the (id,hash) key) - the map 0x3F78 inserts into - and notifies; scripts call it with 0 for locations they release at mission cleanup."
}
```
