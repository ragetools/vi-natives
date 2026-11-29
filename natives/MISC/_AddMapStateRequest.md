---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _ADD_MAP_STATE_REQUEST

```c
// 0xEB259A73699446F5
void _ADD_MAP_STATE_REQUEST(int p0, int p1, int p2, int p3, BOOL p4, BOOL p5, float p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x03C18770",
 "calls": 787,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "142ad6270 into swiss map DAT_14ab7eaf0 keyed by the key hash: entries (requester, value, expiry, priority p4); an existing entry of the same requester is updated and the highest priority wins; value hashes resolved through names-text: 0x1884F554 active, 0xB6152EC3 inactive, 0x077E9145 off, 0x5B12990F enabled, 0x994EDFE1 disabled, 0x2580F5BB removed, 0x28618C59 shootout; withdrawn by 0xE52EA7D1124F"
}
```
