---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _UNLATCH_OBJECT_JOINT

```c
// 0xF9576EEE796A546A
void _UNLATCH_OBJECT_JOINT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450A310",
 "calls": 216,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity,boneIndex) -> FUN_14450d3b0 -> FUN_140488de0(e,bone,0): joint toggle FUN_140488e90(0,-1,1,1); its pair 0x5C99C16D0BAD88EF takes the other branch and sits in the L-M range (LATCH_), this one in the T-U range; scripts call it right before driving a joint open"
}
```
