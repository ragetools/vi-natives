---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_CARRYING_FLAGS_FOR_ENTITY

```c
// 0x828B505A3C543043
void _SET_CARRYING_FLAGS_FOR_ENTITY(Entity p0, int flags, BOOL toggle);
```

## Parameters
* **p0**:
* **flags**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C12AB0",
 "calls": 63,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(dynamic entity, bitmask, BOOL): for each set bit 0..31 calls FUN_1430420e0(entity, bit, BOOL), which sets/clears that bit on the carriable component (shared with _SET_CHARACTER_LEVEL_OF_COMPOUND); scripts pass 4096 and 1 on the player ped and clear them later. | third blind reading agrees: _SET_CARRYING_FLAGS"
}
```
