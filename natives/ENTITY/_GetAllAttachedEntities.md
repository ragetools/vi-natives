---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _GET_ALL_ATTACHED_ENTITIES

```c
// 0x2FAA28C16C830F1C
Any _GET_ALL_ATTACHED_ENTITIES(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08AB0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "145dab260: entity component (140548400) list, count +0x14, 0x90-byte entries with id +0x58 resolved to entities and pushed into a new script array (140aeb590). Scripts call it on the ped's vehicle and foreach over the handles. | blind second reading: _GET_ALL_ATTACHED_ENTITIES"
}
```
