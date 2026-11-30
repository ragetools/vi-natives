---
ns: VEHICLE
aliases: ["_PROTECT_ENTITY_FLAG_A"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DAMAGE_FLAG_A

```c
// 0x211100CAE409CC8F
void _SET_VEHICLE_DAMAGE_FLAG_A(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C6B0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DAMAGE_FLAG_A",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets vehicle damage-config flag 0x3e (component 0x15, same writer as SET_DISABLE_VEHICLE_ENGINE_FIRES etc.); byte-identical to 0x23A7 via helper 144aa5820; used in mission vehicle damage setups; flag meaning unread."
}
```
