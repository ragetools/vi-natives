---
ns: OBJECT
aliases: ["_START_DOOR_SWING_FROM_COORD"]
confidence: rage.tools exe-ghidra-consensus
---
## _START_DOOR_SWING_TOWARDS_POSITION

```c
// 0x5372511E1F717AFE
void _START_DOOR_SWING_TOWARDS_POSITION(Any door, float speed, BOOL toggle, Vector3 coords);
```

## Parameters
* **door**:
* **speed**:
* **toggle**:
* **coords**:

## Research
```json
{
 "rva": "0x03CD90E0",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(door, float, bool, coords): 0x143ae7ff0 derives the swing direction from the coord in the door frame (0x14121af30) then the shared swing start; case 3 of the script switch, case 4 is _START_DOOR_SWING_AWAY_FROM_POSITION with the same args. | blind second reading: _START_DOOR_SWING_TOWARD_POSITION"
}
```
