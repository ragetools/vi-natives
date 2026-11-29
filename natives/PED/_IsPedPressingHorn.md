---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_PRESSING_HORN

```c
// 0x379EC409C764E2E7
BOOL _IS_PED_PRESSING_HORN(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1390",
 "calls": 125,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_PRESSING_HORN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: true if the ped event history (FUN_1450e52e0) holds event type 0xc5 within 250 ms; used on the player beside IS_PED_IN_ANY_VEHICLE/GET_ENTITY_SPEED and before conversations; event 0xc5 unidentified, no list name in IS_PED_PERFORMING_MELEE_ACTION..IS_PED_RAGDOLL fits an event test"
}
```
