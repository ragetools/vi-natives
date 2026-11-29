---
ns: MISC
confidence: rage.tools exe-behaviour+list
---
## REMOVE_POP_MULTIPLIER_SPHERE

```c
// 0x1ACBD22F4F52F0C1
void REMOVE_POP_MULTIPLIER_SPHERE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E8F2E0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(id, bool) -> void: 143b2cc50 takes slot id 0..9 of the 10 x 0x30 pop-multiplier table 0x149269b10 (centre/min +0, radius or max +0x10, ped mult +0x20, vehicle mult +0x24, sphere flag +0x29, active +0x28; 143b2cc80 multiplies the density at a point, 144ea8680 scales a 0..15 count by it), removes it through the script handler vfunc +0x28 and, when bool, 143b2ca80 clears the matching slot; cubanvaul"
}
```
