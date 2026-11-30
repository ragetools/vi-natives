---
ns: ENTITY
aliases: ["SET_WAIT_FOR_COLLISIONS_BEFORE_PROBE", "_SET_PARTICLE_FX_SUPPRESSED_ON_ENTITY"]
confidence: rage.tools estimate low
---
## _SET_WAIT_FOR_COLLISIONS_BEFORE_PROBE

```c
// 0xC556D3E2BE065033
void _SET_WAIT_FOR_COLLISIONS_BEFORE_PROBE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16AD0",
 "calls": 29,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_WAIT_FOR_COLLISIONS_BEFORE_PROBE",
 "estimate_confidence": "low",
 "estimate_evidence": "145b3e030: dynamic entity -> component (141d65440, a portal-tracker-like component) bit 3 of +0x10 set, cleared only when the component exists; scripts clear it on peds at cleanup; GTA V name per modpapi, signature fits, sorts last in its run",
 "scripthook_vi_guess": "SET_WAIT_FOR_COLLISIONS_BEFORE_PROBE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
