---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_WANTED_INCIDENT_TYPE_SEARCH_RADIUS

```c
// 0x920A74A242761CEA
float _GET_WANTED_INCIDENT_TYPE_SEARCH_RADIUS(int p0, BOOL p1, BOOL p2, BOOL p3);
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
 "rva": "0x03E88390",
 "calls": 57,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(config key, byte, bool, bool) -> float: 140f4bce0 finds the 0x2d90-byte config by key (DAT_14a020548), 140bf1bd0 picks the float the flags select; scripts pass incident f_4C/f_69 and use it as a radius in a ped-near-point test"
}
```
