---
ns: VEHICLE
aliases: ["_TRIGGER_VEHICLE_CONTROL_INPUT"]
confidence: rage.tools estimate low
---
## _STOP_VEHICLE_CONTROL_INPUT_MODIFIER

```c
// 0xA6B7FAA17851B238
void _STOP_VEHICLE_CONTROL_INPUT_MODIFIER(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03808370",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_STOP_VEHICLE_CONTROL_INPUT_MODIFIER",
 "estimate_confidence": "low",
 "estimate_evidence": "Same entry list: finds the id and, if entry+0x38 == 1, sets +0x45 (stop request). Scripts call it when intensity <= 0 instead of re-adding, and to end the effect after a tyre burst; sorts after 0xD37D (START)."
}
```
