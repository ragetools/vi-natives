---
ns: OBJECT
aliases: ["SET_OBJECT_GLOW_IN_SAME_TEAM"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_FRAG_DAMAGE_SCALE

```c
// 0x9CD391093154AB0B
void _SET_OBJECT_FRAG_DAMAGE_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17310",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_FRAG_DAMAGE_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, float) -> 144c19c10: physics instance (144e258f0: entity+0x38 or component+0x18) +0x1d8 = value * 0.3333; sibling 0xE809 (172b0) writes +0x1d4 unscaled; scripts always call it right after 0xE809 with the same breakage values (100 on pinned map props, 3 with 1.0 to restore, 0 with SET_ENTITY_INVINCIBLE + SET_DISABLE_FRAG_DAMAGE); sorts SET_OBJECT_FORCE_VEHICLES_TO_AVOID < 0",
 "scripthook_vi_guess": "SET_OBJECT_GLOW_IN_SAME_TEAM",
 "scripthook_vi_confidence": "inferred-medium"
}
```
