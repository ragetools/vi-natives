---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_DOOR_KEEP_OPEN

```c
// 0x148D253A58F70D6A
void _SET_VEHICLE_DOOR_KEEP_OPEN(Vehicle p0, int doorIndex, BOOL toggle);
```

## Parameters
* **p0**:
* **doorIndex**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A92CE0",
 "calls": 31,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Door list component entry for doorIndex (skipped if broken) byte +0x5c bit 0x10 = bool; scripts set 1 right after SET_VEHICLE_DOOR_OPEN on the same doors, 0 on doors 0..3 when resetting | blind second reading: _SET_VEHICLE_DOOR_KEEP_OPEN"
}
```
