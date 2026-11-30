---
ns: ENTITY
aliases: ["_OVERRIDE_SOUND_FOR_ENTITY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _OVERRIDE_ENTITY_PRESET

```c
// 0x44A83F2D92D708CB
void _OVERRIDE_ENTITY_PRESET(Entity p0, Hash preset_hash);
```

## Parameters
* **p0**:
* **preset_hash**:

## Research
```json
{
 "rva": "0x04BF6F30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the entity to a component and loops entries looking up a hash; called right before SET_ENTITY_VISIBLE on a vehicle. | third blind reading agrees: _OVERRIDE_ENTITY_PRESET"
}
```
