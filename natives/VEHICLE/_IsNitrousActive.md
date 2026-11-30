---
ns: VEHICLE
aliases: ["_IS_PARKED_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus
---
## _IS_NITROUS_ACTIVE

```c
// 0x6A3A984C13B3B0E7
BOOL _IS_NITROUS_ACTIVE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89130",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle component (1450572a0) byte +0xac; script checks _HAS_NITROUS(veh) && !this before boosting; GTA V name, signature (Vehicle)->BOOL fits | blind second reading: IS_NITROUS_ACTIVE"
}
```
