---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _SET_DOOR_FLAGS

```c
// 0xCFF9370180BA74AB
void _SET_DOOR_FLAGS(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6DB0",
 "calls": 114,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "door lookup, FUN_1430aae20 loops 37 bits of the u64 mask calling FUN_1430aa990(bit,1) then FUN_14135feb0(door,4,..); literals 34816/528/22528 are flag masks; sorts after E7B4 (FLAG < FLAGS)"
}
```
