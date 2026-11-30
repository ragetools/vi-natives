---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_OVERRIDE_CONTROL_INPUTS

```c
// 0x25E1A7CCE49C0CF5
void _SET_VEHICLE_OVERRIDE_CONTROL_INPUTS(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A94110",
 "calls": 48,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Writes a byte at +0x14c of the vehicle control-input struct (shared with control input natives); scripts set it with handbrake/brake/undriveable when holding a vehicle, 0 to release. | third blind reading agrees: _SET_VEHICLE_OVERRIDE_CONTROL_INPUTS"
}
```
