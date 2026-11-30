---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_HIGHLIGHT_FOR_ENTITY

```c
// 0xD770CEF9B796C4AF
void _SET_HIGHLIGHT_FOR_ENTITY(Entity p0, BOOL toggle, Vector3 colour);
```

## Parameters
* **p0**:
* **toggle**:
* **colour**:

## Research
```json
{
 "rva": "0x03C15440",
 "calls": 5,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Entity + BOOL picks a ped or non-ped highlight value applied with priority 5 (clear with -1), then stores the 16-byte vector. Few callers. | third blind reading agrees: _SET_HIGHLIGHT_LIGHT_ON_ENTITY"
}
```
