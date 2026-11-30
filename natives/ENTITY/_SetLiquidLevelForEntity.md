---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _SET_LIQUID_LEVEL_FOR_ENTITY

```c
// 0xDB504285E131FEF9
void _SET_LIQUID_LEVEL_FOR_ENTITY(Entity p0, float level, float p2);
```

## Parameters
* **p0**:
* **level**:
* **p2**:

## Research
```json
{
 "rva": "0x03C15680",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Archetype extension 0x11 +0x88 gets two floats at +4/+8; values 0..1 (0.75, 0.8, 1-x) in drink/gas fill scripts; next to _SET_MATERIAL_FILL_LEVEL_FOR_ENTITY. | blind second reading: _SET_LIQUID_LEVEL_RANGE_FOR_ENTITY"
}
```
