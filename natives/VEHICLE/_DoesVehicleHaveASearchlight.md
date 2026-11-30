---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _DOES_VEHICLE_HAVE_A_SEARCHLIGHT

```c
// 0xE92BFD6718D9FDC2
BOOL _DOES_VEHICLE_HAVE_A_SEARCHLIGHT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A80D50",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> bool: vehicle weapons component 0x30031 (14518cf10) -> 143d6a8d0, true when any mounted item (+0x58 list, count +0xc4) reports kind 1 (vfunc +0xe0); SET_VEHICLE_SEARCHLIGHT makes the same test before switching, and the script calls SET_VEHICLE_SEARCHLIGHT(veh,1,1,0) when this is true; GTA V DOES_VEHICLE_HAVE_SEARCHLIGHT would sort after DOES_VEHICLE_HAVE_ALL_TAGS (0x3FAF), hence the a"
}
```
