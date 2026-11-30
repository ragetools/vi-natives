---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _TRACK_VEHICLE_POSITION

```c
// 0xB48B18AC6B115480
void _TRACK_VEHICLE_POSITION(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A96270",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets/clears bit 1 of +0x224 on the vehicle's AI component (144db7a10); on enable stores its transform at +0x510 and registers it in a global list. Scripts turn it off on the old player vehicle and on for the new one. Sorts between _TRACK_GET_ROUTE_AT_INDEX and _TRAIN_LEAVE_STATION. | blind second reading: _TRACK_VEHICLE_POSITION"
}
```
