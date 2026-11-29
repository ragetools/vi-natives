---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _IS_VALID_GUID

```c
// 0x0FD8AD026B6D9320
BOOL _IS_VALID_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89B40",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(System.Guid) -> 14213bb90: key 145258940, lookup in GUID map DAT_14a922c08/c10 (0x110-byte groups), true when found; scripts guard 0xC2FB115B1654CE7E(guid) flag reads with it, guids from _GET_INVENTORY_ITEM_GUID 0xCF9E; between IS_TURRET_SEAT and IS_VEHICLE_A_CONVERTIBLE (IS_VEHICLE_DRIVEABLE at 0x4a89b90 sorts out of place)"
}
```
