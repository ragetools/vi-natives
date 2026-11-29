---
ns: PED
aliases: ["SET_POP_CONTROL_SPHERE_THIS_FRAME"]
confidence: rage.tools exe-behaviour-medium
---
## _SET_POP_CONTROL_SPHERE

```c
// 0xC8DA141170B917D8
void _SET_POP_CONTROL_SPHERE(Vector3 p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BDBB90",
 "calls": 63,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vector, radius, unused float): FUN_143b6c640 with priority 4 sets flag 0x14926abee, level 0x14926abf0 and radius 0x14926abf4, and FUN_14275ff90 the population focus position 0x14ab56f50 (level 0x14ab56f70) that ~35 engine functions read; cleared by 0x02A77F5F1904E205 (0 args; FUN_1407e1120 resets the same globals; it sorts just before CLEAR_RAGDOLL_BLOCKING_FLAGS, fitting CLEAR_POP_CONTROL_SPHERE",
 "scripthook_vi_guess": "SET_POP_CONTROL_SPHERE_THIS_FRAME",
 "scripthook_vi_confidence": "inferred-medium"
}
```
