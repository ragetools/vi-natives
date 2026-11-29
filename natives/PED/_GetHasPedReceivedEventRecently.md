---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_HAS_PED_RECEIVED_EVENT_RECENTLY

```c
// 0x07451A88ADFCFC70
BOOL _GET_HAS_PED_RECEIVED_EVENT_RECENTLY(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BCB000",
 "calls": 153,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "FUN_142145aa0: event type <0x124, last time from ped event history FUN_1450e52e0(intel+0x10,type), true if now(DAT_14abbef40)-t < arg3 ms; sibling 0x516A49E480F6F6A7 (next handler) only tests t!=0, so this name sorts before it by the underscore rule; literals 10000/1000 ms"
}
```
