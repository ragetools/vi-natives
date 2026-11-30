---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_BEHAVIOUR_FLAG

```c
// 0xF3A1FCE55EB613D3
void _SET_ENTITY_BEHAVIOUR_FLAG(Entity p0, int flag, BOOL toggle);
```

## Parameters
* **p0**:
* **flag**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C131B0",
 "calls": 76,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(entity, index, BOOL): creates component 0x38 if missing (FUN_14052a0c0) and sets/clears bit index of its bitset +0x10; scripts pass 1, 5, 6, 7 (hidden frozen vehicle, bink render targets). | third blind reading agrees: _SET_ENTITY_BEHAVIOUR_FLAG"
}
```
