---
ns: VEHICLE
aliases: ["_SET_VEHICLE_SOUNDS_ENABLED"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_SPECIAL_LIGHTS

```c
// 0x1B9107B9A2DDFF65
void _SET_VEHICLE_SPECIAL_LIGHTS(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A94780",
 "calls": 378,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Lights component (shared with SET_VEHICLE_BRAKE_LIGHTS/FULLBEAM): writes the 3-bit state at +0x60 bits 3-5 that IS_VEHICLE_SIREN_ON tests, via a reason-4 state setter; 378 calls pass 1 after SET_VEHICLE_ENGINE_ON and SET_VEHICLE_LIGHTS(2). Sorts after SET_VEHICLE_SIREN, so not a SIREN_* name. | blind second reading: _SET_VEHICLE_SPECIAL_SIREN_LIGHTS"
}
```
