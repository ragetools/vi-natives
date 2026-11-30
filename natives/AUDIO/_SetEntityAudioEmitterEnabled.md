---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_AUDIO_EMITTER_ENABLED

```c
// 0x8A6F13E7CB1538E6
void _SET_ENTITY_AUDIO_EMITTER_ENABLED(Entity p0, Hash item, BOOL toggle);
```

## Parameters
* **p0**:
* **item**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BF8930",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "entity component (id 149f14904) item list searched by hash (0 = first), writes the bool at +0x2d of the resolved item; scripts pass (prop, 0, 0/1) next to SET_GRASS_CULL_SPHERE; noun guessed | third blind reading agrees: _SET_ENTITY_EMITTER_ENABLED"
}
```
