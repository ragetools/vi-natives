---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _RELEASE_SCRIPT_ENTITY

```c
// 0x1F0EAFD4F24BE2A6
void _RELEASE_SCRIPT_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C108D0",
 "calls": 778,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves the entity and calls its vfunc +0x1C8(entity, 0); 784 calls, run over lists of held entities at cleanup and on tracked peds no longer visible. | blind second reading: _RELEASE_SCRIPT_ENTITY"
}
```
