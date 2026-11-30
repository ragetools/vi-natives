---
ns: MISC
aliases: ["_TRY_ADD_POI"]
confidence: rage.tools estimate low
---
## _TRY_ADD_LOCATION_STATUS

```c
// 0x3F78690E9BF05522
BOOL _TRY_ADD_LOCATION_STATUS(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E929C0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_ADD_LOCATION_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "Validates (location id, entity) key with a hash via 142B13E50 against location manager 0x1498F80A8, then inserts (id, hash) into map 0x1498F8030 and returns success; 0x05A3 removes entries of that map; scripts pass hash 0xA581DCEC."
}
```
