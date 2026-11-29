---
ns: PED
aliases: ["SET_FORCE_FOOTSTEP_UPDATE"]
confidence: rage.tools estimate low
---
## _FORCE_ALERTNESS

```c
// 0x8132D53686975CF3
void _FORCE_ALERTNESS(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC9E20",
 "calls": 115,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_FORCE_ALERTNESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int) -> FUN_144bec960 -> FUN_142b82a90 writes the int to component 0x15 (FUN_145049640, adds it if missing) sub-object +0x20 -> +0x128, the component SET_PED_ALERTNESS also writes; brackets disagree: after _FORCE_DESPAWN_PERSCHAR (listing-guess, 0x4bc9dc0) this name fails, before FORCE_ALL_HEADING_VALUES_TO_ALIGN (layout, 0x4bc9f20) it fits; one of those two shipped names is ",
 "scripthook_vi_guess": "SET_FORCE_FOOTSTEP_UPDATE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
