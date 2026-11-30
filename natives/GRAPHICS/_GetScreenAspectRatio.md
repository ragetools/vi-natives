---
ns: GRAPHICS
aliases: ["_GET_ASPECT_RATIO"]
confidence: rage.tools exe-ghidra
---
## _GET_SCREEN_ASPECT_RATIO

```c
// 0xF9F0FE6C20641BA6
float _GET_SCREEN_ASPECT_RATIO();
```

## Return value

## Research
```json
{
 "rva": "0x03C0C510",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "returns (float)width/(float)height of two global ints (DAT_1492d7924/28), no args; GTA V official GET_SCREEN_ASPECT_RATIO is float() and sorts in window (GET_ASPECT_RATIO sorts before GET_PED_INDEX..., outside it)"
}
```
