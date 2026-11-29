---
ns: UILOG
confidence: rage.tools exe-behaviour-medium
---
## _UILOG_SET_CACHED_OBJECTIVE_STEP_STATE

```c
// 0xDF8AF69AD9259531
void _UILOG_SET_CACHED_OBJECTIVE_STEP_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CD4A0",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(index, state): FUN_1444cf530 -> FUN_142396d90 bounds-checks the index against the element count (vfunc +0x78) and FUN_142396d40 writes element +0x30 with a field-changed notice; scripts set step 0 to 2 and the rest to 0 (values 0..4) right after 0xBC67; word STATE guessed"
}
```
