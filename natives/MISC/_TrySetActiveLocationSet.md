---
ns: MISC
aliases: ["_TRY_SET_POI_MAP_FOCUS"]
confidence: rage.tools estimate low
---
## _TRY_SET_ACTIVE_LOCATION_SET

```c
// 0x34F5EF7DD059B814
BOOL _TRY_SET_ACTIVE_LOCATION_SET(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E92ED0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_TRY_SET_ACTIVE_LOCATION_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the hash up in map 0x1498F8110 (0x58-byte entries) and on success stores the entry as the active location manager 0x1498F80B8 that the TRY_GET_LOCATION_* natives read; scripts pass literal hashes before adding statuses."
}
```
