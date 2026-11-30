---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_INTERACTION_FLAGS

```c
// 0xD2E2C85DC0E3A3EA
void _SET_ENTITY_INTERACTION_FLAGS(Entity p0, Any flags, BOOL toggle);
```

## Parameters
* **p0**:
* **flags**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C13F90",
 "calls": 368,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(entity, 60-bit mask, BOOL): for each set bit FUN_141430390 sets/clears it in component 0x22's +0x120 bitset (queued if missing); 375 sites set loot/carriable bits such as 8192, 32768, 0x4000000000. | blind second reading: _SET_ENTITY_INTERACTION_OPTION_FLAGS"
}
```
