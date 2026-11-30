---
ns: VEHICLE
aliases: ["SET_VEHICLE_LIGHT_MULTIPLIER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_LIGHTS_FORCED_OFF

```c
// 0xD5CB7CBD91099B78
void _SET_VEHICLE_LIGHTS_FORCED_OFF(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A93BB0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Lights component byte +0x63 bit 1 = bool then refreshes light state (mode 4); scripts set 1 when parking a vehicle after doors shut and engine off, before handbrake | third blind reading agrees: _SET_VEHICLE_LIGHTS_FORCED_OFF",
 "scripthook_vi_guess": "SET_VEHICLE_LIGHT_MULTIPLIER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
