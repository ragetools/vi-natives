---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_HEALTH_COMPONENT_VALUE

```c
// 0x69E888B9B88DD7CB
float _GET_PED_HEALTH_COMPONENT_VALUE(Ped p0, int index);
```

## Parameters
* **p0**:
* **index**:

## Return value

## Research
```json
{
 "rva": "0x04BCCBA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, index) -> obfuscated (xor-rotated) protected float value, min a cap, -1 if absent, through the health component path (shared with _GET_PED_HEALTH_STATE); script: GET_ENTITY_HEALTH - this(ped, 0). | third blind reading agrees: _GET_PED_HEALTH_ATTRIBUTE_VALUE"
}
```
