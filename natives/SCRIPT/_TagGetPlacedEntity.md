---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_GET_PLACED_ENTITY

```c
// 0x3E87DBFD88373C07
Entity _TAG_GET_PLACED_ENTITY(Hash tag);
```

## Parameters
* **tag**:

## Return value

## Research
```json
{
 "rva": "0x04467610",
 "calls": 1992,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "(tag) -> entity: 141dbb200 -> 142a0da50 reads the handle from +0x13070 with no record-type check; scripts call it after 0x5716 succeeds and apply SET_ENTITY_INVINCIBLE / SET_DISABLE_BREAKING. 1994 call sites. | third blind reading agrees: _TAG_GET_PLACED_ENTITY"
}
```
