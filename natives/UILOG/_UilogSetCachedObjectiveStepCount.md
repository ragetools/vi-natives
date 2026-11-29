---
ns: UILOG
confidence: rage.tools exe-behaviour-medium
---
## _UILOG_SET_CACHED_OBJECTIVE_STEP_COUNT

```c
// 0xBC671A895B9B396C
void _UILOG_SET_CACHED_OBJECTIVE_STEP_COUNT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD450",
 "calls": 21,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(count): FUN_1444cf560 -> FUN_141a984e0 on the UILOG object DAT_149e24de8 (the object UILOG_SET_CACHED_OBJECTIVE and _UILOG_PRINT_CACHED_OBJECTIVE use): count 0 clears the element array (vfunc +0x90), else grows it with 0x38-byte elements; scripts: this(2 or 5), then 0xDF8A(i,state) per step, then UILOG_SET_CACHED_OBJECTIVE, _UILOG_PRINT_CACHED_OBJECTIVE; this(0) before _UILOG_CLEAR_CACHED_OBJECTI"
}
```
