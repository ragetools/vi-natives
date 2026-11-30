---
ns: ENTITY
aliases: ["_SET_ANIMATED_ENTITY_FLAGS"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_ALL_ENTITY_CARRYING_FLAGS

```c
// 0xD03378EF82AED379
void _SET_ALL_ENTITY_CARRYING_FLAGS(Entity p0, Any flags);
```

## Parameters
* **p0**:
* **flags**:

## Research
```json
{
 "rva": "0x03C12250",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, 64-bit): reads the flag word that _GET_ENTITY_CARRYING_FLAG and _CAN_PED_CARRY_ANOTHER_ENTITY read (14530f020) and writes flags & 0x1FFFFFFFFFFFFFFF via 141ff0af0 when it differs. Scripts pass 0x200000000. | adjudicated (A)"
}
```
