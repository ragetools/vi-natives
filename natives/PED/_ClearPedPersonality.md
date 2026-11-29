---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_PERSONALITY

```c
// 0x769471CF0B53E802
void _CLEAR_PED_PERSONALITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E83150",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_PERSONALITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CEntity): 0x143eb8730 resolves the entity (0x140350170) and its component 0x14179bba0(ECS +0x9c) and zeroes +0x20; scripts call it after SET_PED_CONFIG_FLAG / SET_PED_COMBAT_ATTRIBUTES and hash setter 0xA2EC0942BAD52D3C; follows the earlier estimate's noun"
}
```
