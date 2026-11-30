---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _ACTIVATE_VEHICLE_FLAG_OVERRIDE

```c
// 0xADABD80B915ED8C2
void _ACTIVATE_VEHICLE_FLAG_OVERRIDE(Vehicle p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A7E1C0",
 "calls": 136,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(vehicle,idx<12,bool) -> FUN_144abe190: creates the vehicle extension (0x3000A) if missing, then FUN_140bca730(+0x3D38,idx,4,bool) sets priority slot 4 (script) of a 12-entry override table; first handler of its file (A range); 0x6619251BCEC81237 clears the same slot"
}
```
