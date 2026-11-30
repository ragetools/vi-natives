---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus-3
---
## _UNREGISTER_DOOR_EVENT_HANDLER

```c
// 0xCBD31FB762AAE2C8
void _UNREGISTER_DOOR_EVENT_HANDLER(Any door);
```

## Parameters
* **door**:

## Research
```json
{
 "rva": "0x03CD9D10",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(door id) 0x143cdb3b0 resolves the door, decrements handler count +0x27 and removes the script entry from list 0x147c229d0; sibling of 0x8508 and the door flag/open-ratio unregisters; scripts pass _GET_DOOR_FROM_HASH | third blind reading agrees: _UNREGISTER_DOOR_CLOSED_HANDLER"
}
```
