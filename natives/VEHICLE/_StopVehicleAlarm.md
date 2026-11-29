---
ns: VEHICLE
aliases: ["SUPPRESS_NEONS_ON_VEHICLE"]
confidence: rage.tools estimate low
---
## _STOP_VEHICLE_ALARM

```c
// 0x2D3301DFFC5A2B99
void _STOP_VEHICLE_ALARM(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A959E0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_STOP_VEHICLE_ALARM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> FUN_141a57870: if bool posts vehicle signal \"HORN\" (0x3E34681F) value 3 via FUN_14158b360, then FUN_14004b3f0 writes 0 to dword slot 0 at component FUN_144ec34b0 +0x48 (START_VEHICLE_ALARM sets bit 0 of +0x18 of the same component); called on locked mission vehicles; sorts after the ped native 0x16CF and before STOP_VEHICLE_HORN",
 "scripthook_vi_guess": "SUPPRESS_NEONS_ON_VEHICLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
