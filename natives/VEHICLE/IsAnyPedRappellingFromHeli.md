---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## IS_ANY_PED_RAPPELLING_FROM_HELI

```c
// 0x3C606152DC93FBC2
BOOL IS_ANY_PED_RAPPELLING_FROM_HELI(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A887C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "GTA V name, untaken, Vehicle -> BOOL; 144aa8d10 accepts type byte +0xfa 5..6 (heli), walks the seats (144db6280/144db6390) and returns true on ped flag +0xe5b bit 0x20 or a seat-ped check; the script returns when passengers > 0 or this is true"
}
```
