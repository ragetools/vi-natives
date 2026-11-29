---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _SET_VOLUME_RESTRICTION_TYPE

```c
// 0x8028CA454FC6BBFA
unsigned int _SET_VOLUME_RESTRICTION_TYPE(int p0, int p1, BOOL p2, BOOL p3);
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
 "rva": "0x0446A520",
 "calls": 63,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "145e51850: the same request as 1C5F without the remove flag; set-up code calls it (vol, 6/7, 0, 0/1) next to _ADD_AMBIENT_AVOIDANCE_RESTRICTION and vehicle-generator disabling; the script-area twin 0x6879640220779097 sorts just before"
}
```
