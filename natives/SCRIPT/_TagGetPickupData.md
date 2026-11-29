---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_PICKUP_DATA

```c
// 0x084EA65F90B3C606
BOOL _TAG_GET_PICKUP_DATA(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467550",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope, &out) -> bool: 144473030 -> 1429fe970 copies the record of the tag in the current script scope; scripts call _TAG_GET_PICKUP(tag) right after it succeeds; X_DATA directly before shipped _TAG_GET_PICKUP as PED_DATA/PROP_DATA precede their getters"
}
```
