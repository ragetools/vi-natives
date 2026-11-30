---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_LIGHT_AREA_HEIGHT

```c
// 0x96E1A749575028DD
void _SET_LIGHT_AREA_HEIGHT(int light, float height);
```

## Parameters
* **light**:
* **height**:

## Research
```json
{
 "rva": "0x04506830",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(light,float) -> FUN_144512520: script light array DAT_14a02d000+0x28 (stride 0x90) +0x58, dirty +0x81; gamemodes sets 0.1 for light type 2 and 1.0 for type 3 with 0xF016; sorts before _SET_LIGHT_COLOUR | third blind reading agrees: _SET_LIGHT_AREA_HEIGHT"
}
```
