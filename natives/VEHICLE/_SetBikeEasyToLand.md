---
ns: VEHICLE
aliases: ["_SET_BIKE_LOCKED_TO_STAND"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_BIKE_EASY_TO_LAND

```c
// 0x4BC5A54C77EE34E7
void _SET_BIKE_EASY_TO_LAND(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8E500",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle,bool): only for vehicle type 7..8 (bikes), sets bit 11 of +0x10 on the bike component SET_BIKE_ON_STAND also uses; official bike setter with matching cells in the window just below SET_BIKE_ON_STAND; scripts pass 0 for model class 6. | blind second reading: SET_BIKE_EASY_TO_LAND"
}
```
