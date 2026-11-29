---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _GET_NEAREST_ROBBERY_SITE

```c
// 0x9CC1940246AC4957
unsigned int _GET_NEAREST_ROBBERY_SITE(Vector3 p0, float p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044691C0",
 "calls": 6,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(coords, radius, bool, bool) -> site hash; 14446ce20 walks the loaded robbery site list DAT_14ab767f0 (count DAT_14ab76970), skips state +0x18c 7 (and 1 if flag), optional +0x2cc filter, closest point via 141408820 within radius^2, returns +0x184; result fed to _GET_NAMED_ROBBERY_SITE_INFO and _SET_ROBBERY_* setters"
}
```
