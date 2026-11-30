---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_VEHICLE_ITEM

```c
// 0xDE8970004F3DF5DE
int _GET_CURRENT_VEHICLE_ITEM(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A829C0",
 "calls": 78,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(vehicle) -> int: vehicle inventory component 0x1E (144e68150) +0x2e0; scripts feed the result to 0x3B68CCEB6494CEB8, which looks it up in the vehicle item table DAT_14a922f20; bracket GET_CURRENT_PED_WEAPON..GET_DEFAULT_UNARMED_WEAPON_HASH"
}
```
