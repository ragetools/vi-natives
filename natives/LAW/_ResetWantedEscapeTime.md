---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _RESET_WANTED_ESCAPE_TIME

```c
// 0xE6A54FA37EBEEFF1
int _RESET_WANTED_ESCAPE_TIME(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8FB70",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(incident id, force) -> int: 143e97220 resolves the incident (141397390); unless force, returns when vfunc +0x88 is true; on a type-1 incident (+0x2b58) returns the computed default 145d22600(inc) and calls 142f50c30(inc, -2), the setter _SET_WANTED_ESCAPE_TIME (0xF1DA) uses, where -2 means computed default; returns -2 otherwise; before RESET_WANTED_LEVEL_DIFFICULTY"
}
```
