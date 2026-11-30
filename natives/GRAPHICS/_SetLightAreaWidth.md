---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_LIGHT_AREA_WIDTH

```c
// 0xF01696A418381024
void _SET_LIGHT_AREA_WIDTH(int light, float width);
```

## Parameters
* **light**:
* **width**:

## Research
```json
{
 "rva": "0x04506880",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(light,float) -> FUN_1445124f0: same light entry +0x5c, dirty +0x81; set to 1.0 beside 0x96E1 for light types 2 and 3; dimension paired with +0x58 | third blind reading agrees: _SET_LIGHT_AREA_WIDTH"
}
```
