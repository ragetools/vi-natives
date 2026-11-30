---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus
---
## _ANIMPOSTFX_SET_TARGET_ENTITY

```c
// 0xE2CCA3D98906D13D
void _ANIMPOSTFX_SET_TARGET_ENTITY(int effectName, Entity p1);
```

## Parameters
* **effectName**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05710",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(effect hash, entity): resolves the entity, checks the postfx exists (fn shared with _PLAY_POSTFX/_RELEASE_POSTFX) and appends (effect, entity) to the 0x50-byte list at 0x14ab76148. Script calls it right after starting effect 0xACF4945B at the entity's coords. | blind second reading: _ANIMPOSTFX_SET_ENTITY"
}
```
