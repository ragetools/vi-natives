---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_IS_FOCUS_TARGET

```c
// 0x676986FEB9A66C53
void _SET_ENTITY_IS_FOCUS_TARGET(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C143D0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Targeting component 0x3B (created when missing): sets flag 28 of its flag set. bankheistsetup sets it 1 after registering a focus_cop focus and 0 on removal, always paired with 3301. SET_ENTITY_IS_IN_VEHICLE does not fit (BOOL arg). | third blind reading agrees: _SET_ENTITY_IS_FOCUS_TARGET"
}
```
