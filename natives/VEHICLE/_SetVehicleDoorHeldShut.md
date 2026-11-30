---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_DOOR_HELD_SHUT

```c
// 0xF130C437FD58B580
void _SET_VEHICLE_DOOR_HELD_SHUT(Vehicle p0, int doorIndex, BOOL toggle);
```

## Parameters
* **p0**:
* **doorIndex**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A92C80",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Door list component entry for doorIndex (skipped if broken) byte +0x5c bit 0x20 = bool; sibling of 0x148D (bit 0x10); one program sets door 4 to 1 | third blind reading agrees: _SET_VEHICLE_DOOR_HELD_OPEN"
}
```
