---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_LOGICAL_VEHICLE_STATE

```c
// 0x67AB7A0838693A63
BOOL _GET_LOGICAL_VEHICLE_STATE(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A83F70",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_LOGICAL_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Same component as 0x4D649D5A; 14006bd00 (shared with _SET_VEHICLE_CONTROL_INPUT_INT) maps the hash to one of 64 slots and returns that slot's state; read alongside 0x4D649D5A in gamemodes."
}
```
