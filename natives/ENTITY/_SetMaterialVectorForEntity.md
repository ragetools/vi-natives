---
ns: ENTITY
confidence: rage.tools exe-ghidra-medium
---
## _SET_MATERIAL_VECTOR_FOR_ENTITY

```c
// 0x81DAE8386FD92B07
void _SET_MATERIAL_VECTOR_FOR_ENTITY(Entity p0, int index, Hash variable, Vector3 value);
```

## Parameters
* **p0**:
* **index**:
* **variable**:
* **value**:

## Research
```json
{
 "rva": "0x03C15940",
 "calls": 8,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "drawable component (144d9fa40, as _SET_MATERIAL_FILL_LEVEL_FOR_ENTITY) slot by index -> shader group +0xa0 -> 144fe4690(group, hash, vector) sets a shader variable; clublaunchparty sets several hashed vectors on slot 0",
 "estimate": "ENTITY::_SET_MATERIAL_VECTOR_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int, hash, vector): FUN_143c24930 -> drawable component FUN_144d9fa40, slot table +0x19 by index -> +0xa0 shader group -> FUN_144fe4690(group, hash, vector); clublaunchparty sets four hashed parameters with vectors; the vector twin of _SET_MATERIAL_FILL_LEVEL_FOR_ENTITY (4D61, a float with the same (entity, 0, hash) arguments), which it must follow"
}
```
