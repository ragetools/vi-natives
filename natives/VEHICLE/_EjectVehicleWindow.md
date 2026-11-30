---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _EJECT_VEHICLE_WINDOW

```c
// 0x68DE53D66EC185BE
void _EJECT_VEHICLE_WINDOW(Vehicle p0, int windowIndex);
```

## Parameters
* **p0**:
* **windowIndex**:

## Research
```json
{
 "rva": "0x04A81320",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "For vehicle types below 7 maps the window index through DAT_1466cea70 to a part id and queues event kind 9 on the function SMASH_VEHICLE_WINDOW and SET_VEHICLE_DOORS_SHUT use; escapetime calls it right after SMASH_VEHICLE_WINDOW with the same index. | blind second reading: _EJECT_VEHICLE_WINDOW"
}
```
