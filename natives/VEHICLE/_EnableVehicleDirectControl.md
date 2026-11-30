---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _ENABLE_VEHICLE_DIRECT_CONTROL

```c
// 0x12200912444685B0
void _ENABLE_VEHICLE_DIRECT_CONTROL(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A81380",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Sets or clears bit 8 of +0x10 of vehicle component 145299740 and fires its change callback 8; the drone script sets it to 1 beside 0xA27B (bit 7) when the player takes control through a script camera. | blind second reading: _ENABLE_VEHICLE_MANUAL_CONTROL"
}
```
