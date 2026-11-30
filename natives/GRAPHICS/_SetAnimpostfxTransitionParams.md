---
ns: GRAPHICS
aliases: ["_SET_ANIMPOSTFX_PROPERTY_VECTOR"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ANIMPOSTFX_TRANSITION_PARAMS

```c
// 0x51E810D95B44FFF6
void _SET_ANIMPOSTFX_TRANSITION_PARAMS(Hash postfxHash, float p1, float p2, float p3);
```

## Parameters
* **postfxHash**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C125E0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(hash, float, float, float) -> FUN_1429115e0 queued on the anim-postfx command list (DAT_14ab76158 lock); arcadegamehunter calls it right after _ANIMPOSTFX_PLAY_TAG on the stackhash. What the floats control is unread. | third blind reading agrees: _SET_ANIMPOSTFX_PARAMS"
}
```
