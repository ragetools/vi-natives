---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _POP_SCRIPT_SIGNAL

```c
// 0x3669B73C80DCFA53
Entity _POP_SCRIPT_SIGNAL(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x029CC300",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(signal hash, int) -> {int, object}: thunk 1429ce1f0 = 1429cd460 with R9B=1 (dequeue) on the hash map 147bc4d20/28 keyed (hash<<32|int), the map _SET_SCRIPT_SIGNAL/_IS_SCRIPT_SIGNAL_SET use; scripts loop while _IS_SCRIPT_SIGNAL_SET(h,0), call it and read [1]->f_8; 1485 is the same read without dequeue"
}
```
