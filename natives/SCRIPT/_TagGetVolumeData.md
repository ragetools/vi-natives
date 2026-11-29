---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_VOLUME_DATA

```c
// 0x92CC222DF2B386FC
BOOL _TAG_GET_VOLUME_DATA(unsigned int p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467BE0",
 "calls": 228,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_144471d10 -> FUN_142a04540(mgr, name, set): same set/name lookup as the vehicle record, copies a 96-byte record (volume definition) to arg3, returns found; set literal 0x28618C59 = shootout; pairs with 0x56681708268EE031"
}
```
