---
ns: PHYSICS
confidence: rage.tools exe-ghidra-consensus-3
---
## _ROPE_GET_ENTITY_ROPES

```c
// 0x772D41C89A888352
BOOL _ROPE_GET_ENTITY_ROPES(Entity p0, int ropeHash, Any outRopes);
```

## Parameters
* **p0**:
* **ropeHash**:
* **outRopes**:

## Return value

## Research
```json
{
 "rva": "0x044617C0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Entity rope manager (144480080(entity,0)); 14447fc70 counts the live ropes of the hash group, sizes the script array and fills it with handles, returns success; script then tests the array for null | third blind reading agrees: _ROPE_GET_ENTITY_ROPES_BY_TAG"
}
```
