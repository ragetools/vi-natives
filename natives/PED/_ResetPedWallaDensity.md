---
ns: PED
confidence: rage.tools exe-behaviour
---
## _RESET_PED_WALLA_DENSITY

```c
// 0x6A7450138E6A4C29
void _RESET_PED_WALLA_DENSITY();
```

## Research
```json
{
 "rva": "0x03CD6310",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> void: 143c78de0(-1.0, -1.0, 0) = the core SET_PED_WALLA_DENSITY (0x3cd8960 via 143cdcc50) uses, negative values select the defaults for 0x1492dcd64/68/6c; sorts after _RESET_MILLISECONDS_PER_GAME_MINUTE"
}
```
