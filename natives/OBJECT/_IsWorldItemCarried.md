---
ns: OBJECT
aliases: ["_IS_WORLD_ITEM_ATTACHED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_WORLD_ITEM_CARRIED

```c
// 0xF8BC94CEA4A8CD35
BOOL _IS_WORLD_ITEM_CARRIED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0E30",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Entity must be an object (type 4); returns int at +600 of the record shared with _GET_ENTITY_CARRYING_FLAG. Scripts skip items that are true before setting the carrying flag. | third blind reading agrees: _IS_WORLD_ITEM_BEING_CARRIED"
}
```
