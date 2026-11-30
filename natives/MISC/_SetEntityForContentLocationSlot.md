---
ns: MISC
aliases: ["_SET_ENTITY_FOR_LOCATION_SLOT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_ENTITY_FOR_CONTENT_LOCATION_SLOT

```c
// 0x65F45909812A5248
void _SET_ENTITY_FOR_CONTENT_LOCATION_SLOT(Any locationSlot, Entity p1);
```

## Parameters
* **locationSlot**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD72B0",
 "calls": 235,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "{hash,index} cell -> entry of content-location table 0x149e25070 (read by _GET_PERSCHAR_OF_CONTENT_LOCATION_SLOT); slot [index] (+0x50, stride 0x40, count +0x4c) set to the entity, (script,key) kept in 0x1492dfad0, removed when entity is 0; scripts pass perschar peds. | adjudicated (A)"
}
```
