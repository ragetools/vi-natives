---
ns: VEHICLE
confidence: rage.tools exe-ghidra-medium
---
## _IS_VEHICLE_ANY_TYRE_BURST

```c
// 0xF6EEA69D3C3FC26A
BOOL _IS_VEHICLE_ANY_TYRE_BURST(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89CD0",
 "calls": 21,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Vehicle type +0xfa < 9, wheel component 14515d910 list (+0x94 count, +0x98 array): true if any wheel has flag bit 38 at +0x1190; scripts test it beside IS_VEHICLE_WHEEL_DESTROYED, deformation and engine health as damage.",
 "estimate": "VEHICLE::_IS_VEHICLE_ANY_TYRE_BURST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle with type +0xfa <= 8 -> component 14515d910 wheel list (+0x94/+0x98), true if any element has bit 0x40 at +0x1194; scripts treat it like undriveable; between IS_VEHICLE_ALARM_ACTIVATED and IS_VEHICLE_ATTACHED_TO_TOW_TRUCK"
}
```
