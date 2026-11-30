---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _REMOVE_PARTICLE_FX_GLOBALLY

```c
// 0x4660FB5C51610A71
void _REMOVE_PARTICLE_FX_GLOBALLY();
```

## Research
```json
{
 "rva": "0x03C11430",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "No args: visits every live 0x10a0-byte record of pool 0x14a92ea20 (iterator shared with REMOVE_PARTICLE_FX_IN_RANGE) with callback 143374220; gamemodes calls it before REMOVE_SHOCKING_EVENT_SPAWN_BLOCKING_AREAS and CLEAR_AREA. | third blind reading agrees: _REMOVE_PARTICLE_FX_GLOBALLY"
}
```
