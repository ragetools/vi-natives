---
ns: OBJECT
aliases: ["_SET_OBJECT_BREAK_SCALE", "_SET_OBJECT_FRAGMENT_DAMAGE_HEALTH"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_OBJECT_FRAG_BREAK_SCALE

```c
// 0xE809A77600466002
void _SET_OBJECT_FRAG_BREAK_SCALE(Object p0, float scale);
```

## Parameters
* **p0**:
* **scale**:

## Research
```json
{
 "rva": "0x04C172B0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Object fragment/physics instance (144e258f0) +0x1d4 = float; scripts pass 0 with invincible/SET_DISABLE_FRAG_DAMAGE, 100 before killing a pinned map entity, 0.7/0.85 otherwise (modpapi guide: _SET_OBJECT_BREAK_SCALE, outside the window)",
 "estimate": "OBJECT::_SET_OBJECT_FRAGMENT_DAMAGE_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object -> fragment instance 144e258f0 +0x1d4 = float; callers pass 100.0, 10.0, 1.0, 0.85 beside SET_ENTITY_HEALTH on pinned map entities; between SET_OBJECT_FORCE_VEHICLES_TO_AVOID and _SET_OBJECT_KICKABLE; the pairing with GET_OBJECT_FRAGMENT_DAMAGE_HEALTH is not verified"
}
```
