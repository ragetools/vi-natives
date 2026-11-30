---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_LIGHT_SHADOWS_ENABLED

```c
// 0xFD87F42BFDE69021
void _SET_LIGHT_SHADOWS_ENABLED(int light, BOOL toggle);
```

## Parameters
* **light**:
* **toggle**:

## Research
```json
{
 "rva": "0x04506AE0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(light,bool) -> FUN_144512360: light entry byte +0x42, dirty +0x81; flag meaning guessed, name sorts between _SET_LIGHT_POSITION and _SET_LIGHT_TANGENT | third blind reading agrees: _SET_LIGHT_SHADOWS_ENABLED"
}
```
