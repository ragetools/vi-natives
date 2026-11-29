---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _RESET_SPAWN_BLOCKING_AREAS

```c
// 0x3A33291F0FB70F9A
void _RESET_SPAWN_BLOCKING_AREAS();
```

## Research
```json
{
 "rva": "0x03E8F9F0",
 "calls": 23,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "(): thunk_FUN_145baa100 calls FUN_14121cb60 on all 16 slots 0x1498f8290..0x1498f8470 (stride 0x20), the slots REMOVE_DISPATCH_SPAWN_BLOCKING_AREA (0x797223A4, via thunk_FUN_142f395f0) clears one of; this is GTA V RESET_DISPATCH_SPAWN_BLOCKING_AREAS, but that name sorts before RESET_PLAYER_ARREST_STATE (0x3E8F900, a ped law reset, credible), so a bracket name is given"
}
```
