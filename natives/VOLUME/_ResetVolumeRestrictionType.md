---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _RESET_VOLUME_RESTRICTION_TYPE

```c
// 0x1C5FD52FA5B1E5BE
unsigned int _RESET_VOLUME_RESTRICTION_TYPE(int p0, int p1, BOOL p2, BOOL p3);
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
 "rva": "0x0446A090",
 "calls": 47,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "14446b950: (volume via class 0x2A72C62B, type < 25 as a bit, bool) queued to DAT_14ab5ce68 (141a0ea10) with remove flag byte +0x43 = 1; cleanup code calls it to undo 0x8028CA454FC6BBFA(vol, 6, 0, 1); the script-area twin 0xE1B0BCC79A07F917 (144f1f810) sorts just before"
}
```
