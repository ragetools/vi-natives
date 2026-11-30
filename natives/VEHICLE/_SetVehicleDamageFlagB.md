---
ns: VEHICLE
aliases: ["_PROTECT_ENTITY_FLAG_B"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DAMAGE_FLAG_B

```c
// 0x23A7A4429A41EACE
void _SET_VEHICLE_DAMAGE_FLAG_B(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C710",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DAMAGE_FLAG_B",
 "estimate_confidence": "low",
 "estimate_evidence": "Same code as 0x2111 (144aa5820 -> damage-config flag 0x3e on component 0x15); next handler, so a second entry point for one flag; called with SET_DISABLE_SUPERDUMMY and tyre/wheel break toggles."
}
```
