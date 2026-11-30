---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## DOES_VEHICLE_HAVE_WEAPONS

```c
// 0x73ECAFC5B85FCEBB
BOOL DOES_VEHICLE_HAVE_WEAPONS(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A81010",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: true when 144e681a0 finds a match in the vehicle's inventory (component 0x1E family) for the filter 1455321f0 builds, or component 144eb3780 +0x14 bit 7; both call sites gate 0x7F03 (vehicle weapons for the player ped) on it and then test weapon hashes; sorts after 0x8D19 and before 0x59FF; CONFLICT: the name is held by 0xCB6DC38CD04024A4 at 0x44C01F0 (model-verified-medium, a t"
}
```
