---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_MASK_PARAMS

```c
// 0xF710FD0F34B47934
void _SET_ENTITY_MASK_PARAMS(float p0, float p1, float p2, float p3, float p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x03C14720",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Stores five floats into globals DAT_147b94444..54 and nothing else; meditationminigame calls it (0,0.5,0,0,0) right after _ADD_ENTITY_TO_ENTITY_MASK_WITH_INTENSITY. Region edge, sorts before SET_ENTITY_MAX_HEALTH. | third blind reading agrees: _SET_ENTITY_MASK_PARAMS"
}
```
