---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus-3
---
## _UNREGISTER_DOOR_ENTITY_HANDLER

```c
// 0x8508E2CB3193B91F
void _UNREGISTER_DOOR_ENTITY_HANDLER(Any door);
```

## Parameters
* **door**:

## Research
```json
{
 "rva": "0x03CD9CC0",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(door id) 0x143cdb3c0 resolves the door (0x140686700), decrements its handler count +0x28 and removes the script entry from list 0x147c229e0; family of _UNREGISTER_DOOR_FLAG_CHANGED_HANDLER; scripts pass _GET_DOOR_FROM_HASH | third blind reading agrees: _UNREGISTER_DOOR_BROKEN_HANDLER"
}
```
