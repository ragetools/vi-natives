---
ns: PLAYER
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_PLAYER_TARGETABILITY_OF_ENTITY

```c
// 0xE62D59D72E80E65E
void _SET_PLAYER_TARGETABILITY_OF_ENTITY(Entity p0, int mode);
```

## Parameters
* **p0**:
* **mode**:

## Research
```json
{
 "rva": "0x04508500",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Creates the entity's targetting component (0x3B, shared with _SET_ENTITY_TARGETTABLE) if it is missing and writes mode 0..2 to +0xf0; a value above 2 resets it to 3. Scripts set 0 on recruited peds next to the target-action disable flags. | adjudicated (A)"
}
```
