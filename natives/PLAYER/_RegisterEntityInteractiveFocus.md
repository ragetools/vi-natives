---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_INTERACTIVE_FOCUS

```c
// 0xB25C555AF7717B77
unsigned int _REGISTER_ENTITY_INTERACTIVE_FOCUS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04504A50",
 "calls": 715,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_REGISTER_ENTITY_INTERACTIVE_FOCUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, CEntity 0xB1389614) -> id: descriptor kind 4 (FUN_145224aa0) registered by FUN_1400b9980 into pools DAT_149e24f58/f60; released by the shipped _UNREGISTER_INTERACTIVE_FOCUS, so the noun follows it; must sort after PLAYER_PED_ID and before _REGISTER_INTERACTION_GROUP_FROM_STRUCT, which rules out _REGISTER_INTERACTIVE_FOCUS itself"
}
```
