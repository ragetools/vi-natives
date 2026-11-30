---
ns: OBJECT
confidence: rage.tools exe-ghidra-adjudicated
---
## _RESET_DOOR_ENTITY_FLAG

```c
// 0xCC07BD2C9EB2F4BA
void _RESET_DOOR_ENTITY_FLAG(Any door);
```

## Parameters
* **door**:

## Research
```json
{
 "rva": "0x03CD6120",
 "calls": 98,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Door id -> door record -> entity (+0x2C) -> entity door component, clears byte +0x90; reaches the helpers _GET_DOOR_ENTITY_FLAG uses; scripts call it right after the door-flags request 0x3952 on the same _GET_DOOR_FROM_HASH door. | adjudicated (A)"
}
```
