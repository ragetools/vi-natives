---
ns: VOLUME
confidence: rage.tools exe-behaviour-medium
---
## _DO_VOLUMES_INTERSECT

```c
// 0xE5FF2A5FBF08962C
BOOL _DO_VOLUMES_INTERSECT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A80C20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(volume, volume) -> bool: both ints resolved with 140e49db0 (class 0x2A72C62B), then 14266fdb0 recurses into aggregate children (+0x60/+0x68) and compares bounds with VCMPLTPS: a volume-volume overlap test; scripts pass a _CREATE_VOLUME_BY_HASH result already checked with DOES_VOLUME_EXIST; DO_ sorts below DOES_ so it fits before 0x038E and _DOES_VEHICLE_HAVE_DOOR"
}
```
