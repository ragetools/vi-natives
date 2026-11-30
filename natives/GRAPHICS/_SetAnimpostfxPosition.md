---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ANIMPOSTFX_POSITION

```c
// 0x8D49840EF45D8215
void _SET_ANIMPOSTFX_POSITION(Hash postfxHash, Vector3 coords, float strength, BOOL p3, BOOL p4, BOOL p5, BOOL p6);
```

## Parameters
* **postfxHash**:
* **coords**:
* **strength**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03C12500",
 "calls": 2,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(hash, vector, float, 4 BOOL) -> FUN_140b2bdb0 queued on the anim-postfx command list (same lock/queue as the postfx setters); gamemodes passes an entity's coords and a camera-distance falloff 0.1..1, coastguardraid after _ANIMPOSTFX_PLAY_TAG. | third blind reading agrees: _SET_ANIMPOSTFX_FOCUS_POSITION"
}
```
