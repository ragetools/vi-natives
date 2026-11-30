---
ns: OBJECT
aliases: ["_SET_DOOR_TARGET_STATE_AT_COORD"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_DOOR_RATIO_TOWARDS_POSITION

```c
// 0x5FADB2F0AE3EEE7D
void _SET_DOOR_RATIO_TOWARDS_POSITION(Any door, float ratio, BOOL requestDoor, Vector3 coords, int flags);
```

## Parameters
* **door**:
* **ratio**:
* **requestDoor**:
* **coords**:
* **flags**:

## Research
```json
{
 "rva": "0x03CD6FE0",
 "calls": 31,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "_SET_DOOR_OPEN_RATIO core with mode byte 5 and Vector3 at +0xF4 (FUN_143ae9720 with the position); script helper uses it for the first coord pair, 0x3A20 for the second; ratio 1.0 or abs(angle). | third blind reading agrees: _SET_DOOR_SWING_TOWARDS_POSITION"
}
```
