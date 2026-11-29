---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SET_FIXTURE_ROBBERY_INFO

```c
// 0x2E10519A07E5E22B
BOOL _SET_FIXTURE_ROBBERY_INFO(unsigned int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x0446A160",
 "calls": 71,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "14446b550: site by hash in DAT_14ab76980, item by (class kind, index) via 14055d640, then the same writers as D987 (142e04d50...); scripts pass the randomised safe/till info (f_20 = Random) with the site and index"
}
```
