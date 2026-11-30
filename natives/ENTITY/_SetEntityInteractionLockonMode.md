---
ns: ENTITY
aliases: ["_SET_ENTITY_INTERACTION_MODE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_INTERACTION_LOCKON_MODE

```c
// 0xF3E7324A20472DA9
void _SET_ENTITY_INTERACTION_LOCKON_MODE(Entity p0, int mode);
```

## Parameters
* **p0**:
* **mode**:

## Research
```json
{
 "rva": "0x03C13FF0",
 "calls": 188,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Entity types 2..4: clamps mode to 0..5 and writes +0xe8 of the targeting component 0x3B (created when mode != 0; shared with SET_ENTITY_CAN_BE_TARGETED_WITHOUT_LOS/_SET_ENTITY_TARGETTABLE). Scripts set 2 on allies, 0 when done. Sits in the INTERACTION block. | third blind reading agrees: _SET_ENTITY_INTERACTION_LOCKON_PRIORITY"
}
```
