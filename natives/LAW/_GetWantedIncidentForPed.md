---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_WANTED_INCIDENT_FOR_PED

```c
// 0xC6083B9EAAA46238
int _GET_WANTED_INCIDENT_FOR_PED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E88160",
 "calls": 397,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(ped, jurisdiction hash or 0, bool) -> int: ped law component (FUN_14053c150) slot +0x56f0 + i*0x1e0 for the hash -> incident record -> int at +0x2c2c, else -1; scripts pass the result to IS_INCIDENT_VALID, 0x0D1C6CB33404B6AE and SET_DISPATCH_COPS_FOR_PLAYER; between _GET_VEHICLE_FROM_INDEXED_ITEM and GET_WANTED_LEVEL_THRESHOLD"
}
```
