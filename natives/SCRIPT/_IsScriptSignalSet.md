---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _IS_SCRIPT_SIGNAL_SET

```c
// 0x53DA7F430ADB8710
BOOL _IS_SCRIPT_SIGNAL_SET(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x029CC3D0",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "callee 1429cdfc0: key (hash<<32|int) in map DAT_147bc4d28, true when the entry value list is non-empty; scripts: if (53DA(h,0)) {act; 967A(h,0)}; set by 0x1E5C"
}
```
