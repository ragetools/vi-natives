---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list
---
## IS_VEHICLE_SIREN_ON

```c
// 0x2BD8340A7E0612F6
BOOL IS_VEHICLE_SIREN_ON(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A7E0",
 "calls": 36,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(veh)->bool: comp 0x1C (144e9dbe0) byte +0x60 tested by 1451ba590 ((b&0x38)!=0); neighbour 0xC32047AEEAF9E21B runs the same test AND NOT 1409acd90 (muted) = SIREN_AUDIO_ON, 0x72A0 after it = SPRAYABLE: the three GTA V names fill (SEAT_FREE,STOLEN) in order; callers are emergency scripts",
 "scripthook_vi_guess": "IS_VEHICLE_SIREN_ON",
 "scripthook_vi_confidence": "inferred-medium"
}
```
