---
ns: VEHICLE
aliases: ["_CLEAR_NAMED_VEHICLE_STATE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_NAMED_VEHICLE_CONTROL_INPUT

```c
// 0x7DA10FE89C13A666
void _CLEAR_NAMED_VEHICLE_CONTROL_INPUT(Vehicle p0, Hash inputName, int mode, int p3);
```

## Parameters
* **p0**:
* **inputName**:
* **mode**:
* **p3**:

## Research
```json
{
 "rva": "0x04A7FB30",
 "calls": 26,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Vehicle component (31-user getter) -> 14006bd00 maps the hash to a slot (shared with _SET_VEHICLE_CONTROL_INPUT_INT), 14006d920 applies it with mode clamped 0..2 (shared with SET_VEHICLE_BRAKE_LIGHTS); scripts call (veh, hash, 0, 0) after checking 0xFC9D0AD97D30A03C(veh, hash). | third blind reading agrees: _CLEAR_OVERRIDE_VEHICLE_CONTROL_INPUT"
}
```
