---
ns: OBJECT
aliases: ["_SET_DOOR_INTERACTION_MODE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_DOOR_LOCK_STATE

```c
// 0x1DE879FD25AF2169
void _SET_DOOR_LOCK_STATE(Any door, int state);
```

## Parameters
* **door**:
* **state**:

## Research
```json
{
 "rva": "0x03CD6E00",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Stores an int at +0x10 of the door component; scripts clear it with 0 or pass a door config state, next to SET_DOOR_OPEN_RATIO. | third blind reading agrees: _SET_DOOR_LOCK_STATE"
}
```
