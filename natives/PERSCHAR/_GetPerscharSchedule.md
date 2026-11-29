---
ns: PERSCHAR
confidence: rage.tools exe-behaviour
---
## _GET_PERSCHAR_SCHEDULE

```c
// 0x71BFC8A6314BF498
int _GET_PERSCHAR_SCHEDULE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE120",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "perschar info hash -> FUN_1421452e0: record +0x120 (the hash _SET_PERSCHAR_SCHEDULE writes, FUN_141cd5e70), else +0x118, else default +0x18, else the running schedule (+0x180); scripts save it and later restore it with _SET_PERSCHAR_SCHEDULE(pc, saved); sorts between _GET_PERSCHAR_POSITION and _GET_PERSCHAR_VEHICLE"
}
```
