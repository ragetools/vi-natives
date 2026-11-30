---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus
---
## _SET_LIGHT_FALLOFF

```c
// 0x7EB0DE33FDE2E64E
void _SET_LIGHT_FALLOFF(int light, float falloff);
```

## Parameters
* **light**:
* **falloff**:

## Research
```json
{
 "rva": "0x04506990",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(light,float) -> FUN_144512420: light entry +0x4c, dirty +0x80; set to 2.5 when the light is created; between _SET_LIGHT_DIRECTION and _SET_LIGHT_INTENSITY | blind second reading: _SET_LIGHT_FALLOFF"
}
```
