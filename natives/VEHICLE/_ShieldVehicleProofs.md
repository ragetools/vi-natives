---
ns: VEHICLE
aliases: ["_SET_WITNESS_REPORTS_ENABLED_FOR_VEHICLE"]
confidence: rage.tools estimate low
---
## _SHIELD_VEHICLE_PROOFS

```c
// 0x05ACF97CB2FF90DC
void _SHIELD_VEHICLE_PROOFS(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A954A0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SHIELD_VEHICLE_PROOFS",
 "estimate_confidence": "low",
 "estimate_evidence": "Component (SharedBy6, also SET_ENTITY_INVINCIBLE) dword +0x10 bit 13 = !bool, or queues component 0x17 when disabling and absent; heist script calls it with 0 right after SET_ENTITY_PROOFS clears."
}
```
