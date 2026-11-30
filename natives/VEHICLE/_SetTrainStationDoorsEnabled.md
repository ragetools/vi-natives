---
ns: VEHICLE
aliases: ["_SET_TRAIN_STATIONARY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_TRAIN_STATION_DOORS_ENABLED

```c
// 0x1440C81C22EFF31E
void _SET_TRAIN_STATION_DOORS_ENABLED(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A91730",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Vehicle type 0xC-0xE (train); sets bit 9 of the train record flags. Called with 0 beside SET_TRAIN_STOPS_FOR_STATIONS and destruction toggles on mission trains. Exact flag meaning guessed. | third blind reading agrees: _SET_TRAIN_STATION_STOPS_ENABLED"
}
```
