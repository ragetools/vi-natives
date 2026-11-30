---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus
---
## _SET_LIGHT_VISIBLE

```c
// 0xE998671F8936516F
void _SET_LIGHT_VISIBLE(int light, BOOL toggle);
```

## Parameters
* **light**:
* **toggle**:

## Research
```json
{
 "rva": "0x04506BE0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(light,bool) -> FUN_1445122d0: light entry byte +0x40, dirty +0x81; set to 1 when the light is created; sorts after _SET_LIGHT_TYPE | blind second reading: _SET_LIGHT_VISIBLE"
}
```
