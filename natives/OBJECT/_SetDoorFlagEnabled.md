---
ns: OBJECT
aliases: ["_SET_DOOR_FLAG"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_DOOR_FLAG_ENABLED

```c
// 0xE7B4FE10ADC1E3B8
void _SET_DOOR_FLAG_ENABLED(Any p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03CD6D50",
 "calls": 1179,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "door lookup (shared with _CLOSE_DOOR), FUN_1430aa990 builds {mask,value} for one flag bit with the bool, FUN_14135feb0(door,4,..) applies it; 1179 calls (door, flag, bool). Renamed: SetDoorFlag is a prefix of SetDoorFlags and would sort after CFF9, but it lies before it"
}
```
