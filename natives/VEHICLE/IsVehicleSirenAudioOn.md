---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list
---
## IS_VEHICLE_SIREN_AUDIO_ON

```c
// 0xC32047AEEAF9E21B
BOOL IS_VEHICLE_SIREN_AUDIO_ON(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A780",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "GTA V (Vehicle) -> BOOL fits the cells; the only list name in IS_VEHICLE_SEAT_FREE..IS_VEHICLE_SIREN_ON; code: lights/siren component 0x1C (144e9dbe0) +0x60 siren-on test 1451ba590 (the same test as IS_VEHICLE_SIREN_ON) AND NOT 1409acd90 (audio mode flags); callers are emergency-vehicle scripts",
 "scripthook_vi_guess": "IS_VEHICLE_SIREN_AUDIO_ON",
 "scripthook_vi_confidence": "inferred-medium"
}
```
