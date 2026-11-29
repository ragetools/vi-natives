---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_DECISION_MAKER_FLAG

```c
// 0xCA1DD9726ADFE8A4
void _SET_PED_DECISION_MAKER_FLAG(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15A50",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_DECISION_MAKER_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, BOOL): FUN_143c24870 sets bit 0 of +0xd48 of the ped component FUN_144fdf400 (the decision-maker component in the maps); scripts call it beside SET_BLOCKING_OF_NON_TEMPORARY_EVENTS and combat/flee attributes; bracket SET_PARTICLE_FX_OVERRIDE..SET_SCRIPT_GFX_DRAW_ORDER"
}
```
