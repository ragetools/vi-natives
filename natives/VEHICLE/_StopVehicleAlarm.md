---
ns: VEHICLE
aliases: ["SUPPRESS_NEONS_ON_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _STOP_VEHICLE_ALARM

```c
// 0x2D3301DFFC5A2B99
void _STOP_VEHICLE_ALARM(Vehicle p0, BOOL stopHorn);
```

## Parameters
* **p0**:
* **stopHorn**:

## Research
```json
{
 "rva": "0x04A959E0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "If bool, posts the vehicle signal HORN stop (shared with _STOP_VEHICLE_HORN), then zeroes the horn component +0x48; scripts call it beside SET_VEHICLE_ALARM(v,0) and after EXPLODE_VEHICLE. | third blind reading agrees: _STOP_VEHICLE_ALARM",
 "scripthook_vi_guess": "SUPPRESS_NEONS_ON_VEHICLE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
