---
ns: PED
aliases: ["_GET_PED_HAS_CARRIED_ENTITY_WITH_TAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_HAS_CARRIED_ENTITY_OF_TYPE

```c
// 0x9B018BA07C9BDEA3
BOOL _GET_PED_HAS_CARRIED_ENTITY_OF_TYPE(Ped p0, int type);
```

## Parameters
* **p0**:
* **type**:

## Return value

## Research
```json
{
 "rva": "0x04BCC990",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Gets up to 6 carriable entities of the ped and returns true if any's carry type/state (same callee 0x8030 tests for 1,2,5) equals the int; script skips a scene if the player has type 3. | third blind reading agrees: _GET_PED_HAS_CARRIED_ENTITY_OF_TYPE"
}
```
