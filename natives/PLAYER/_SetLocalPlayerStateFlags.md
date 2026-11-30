---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_LOCAL_PLAYER_STATE_FLAGS

```c
// 0xE0550C30FFE276C6
void _SET_LOCAL_PLAYER_STATE_FLAGS(int player, int mask, BOOL toggle);
```

## Parameters
* **player**:
* **mask**:
* **toggle**:

## Research
```json
{
 "rva": "0x04506C30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(player,mask,bool) -> FUN_144512270: local player ped info +0x10a0 subobject byte +0x27f8: true ORs the mask, false clears it; one call (player,1,0) before CLEAR_PED_TASKS | third blind reading agrees: _SET_LOCAL_PLAYER_CONTROL_FLAGS"
}
```
