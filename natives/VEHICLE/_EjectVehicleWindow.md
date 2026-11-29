---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _EJECT_VEHICLE_WINDOW

```c
// 0x68DE53D66EC185BE
void _EJECT_VEHICLE_WINDOW(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81320",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_EJECT_VEHICLE_WINDOW",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, int window) void: for vehicle types below 7 maps the index through DAT_1466cea70 (0x53..0x58, 0x51, 0x52: window part ids) and queues 142b89070(veh, part, 0.0, 0, zero offset, 9, -1), a deferred part-damage event; the script calls it with the same index straight after SMASH_VEHICLE_WINDOW; bracket after 0x053D before 0x1220 (ENABLE_)"
}
```
