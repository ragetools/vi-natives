---
ns: VEHICLE
aliases: ["_CLEAR_FORCED_VEHICLE_STATE"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_CUSTOM_VEHICLE_STATE

```c
// 0xBF4D48DAFE1A0EC1
void _CLEAR_CUSTOM_VEHICLE_STATE(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A7F9C0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves the vehicle, zeroes byte +0x3C00 of component 144dc4490; setter 0x54C380911DBA2857 writes the same byte (values 1,4,10,16,21) and scripts call one or the other on the same branch. | blind second reading: _CLEAR_FORCED_VEHICLE_STATE"
}
```
