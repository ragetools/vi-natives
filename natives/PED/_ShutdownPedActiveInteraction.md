---
ns: PED
confidence: rage.tools estimate low
---
## _SHUTDOWN_PED_ACTIVE_INTERACTION

```c
// 0xD26887942AEDDDC6
void _SHUTDOWN_PED_ACTIVE_INTERACTION(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C16BE0",
 "calls": 111,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_SHUTDOWN_PED_ACTIVE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: CPed -> intelligence component FUN_144f013e0 -> 14098f910 frees the 0x1350-byte object at +0x110 (target entity id at its +0x68), clears +0x540 and bit 10 of +0x5a0; also called from the component reset 14098f790; real bracket is SET_TRANSITION_TIMECYCLE_MODIFIER..START_ENTITY_FIRE (the SET_PARTICLE_FX_* anchors break order); the object is still unidentified"
}
```
