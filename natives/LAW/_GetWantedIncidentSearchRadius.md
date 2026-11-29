---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_WANTED_INCIDENT_SEARCH_RADIUS

```c
// 0xCB05E36A4C6A877F
float _GET_WANTED_INCIDENT_SEARCH_RADIUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88330",
 "calls": 23,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "incident id -> float: wanted incident (+0x2b58 == 1), 140c22eb0 picks a float from its type record (140f4bca0) by flags +0xb26e/+0xb26f through 140bf1bd0 (+0x28..+0x50); the same float 0x920A returns for explicit flags is used as a distance around the player; search rests on that use"
}
```
