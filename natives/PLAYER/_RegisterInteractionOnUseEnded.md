---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_INTERACTION_ON_USE_ENDED

```c
// 0x5223E33416987939
void _REGISTER_INTERACTION_ON_USE_ENDED(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04504FC0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(interaction, delegate) -> void: FUN_144513cf0 resolves CPlayerAction and FUN_1436cf270 appends to list +0x838, next to 0x9F9B's +0x810; scripts register both on the same action, the 0x9F9B callback sets child flag bit 1 (0xE269) and this one clears it (0x1E21), so it closes what 0x9F9B opens; ON_USE_CHANGED (0x738C) < ENDED < _REGISTER_STANDALONE_INTERACTION keeps order (wave 3 suggested _ON_USE_"
}
```
