---
ns: LAW
aliases: ["_ABSOLVE_PED_BY_JURISDICTION"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ABSOLVE_PED_BY_FACTION

```c
// 0xF617195306751EC8
void _ABSOLVE_PED_BY_FACTION(Entity p0, int faction_hash, BOOL toggle);
```

## Parameters
* **p0**:
* **faction_hash**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C04080",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Called with the player ped, Hash(\"law\") and 0 at prologue start, 1 on restore; sits just before _ABSOLVE_PED_CRIMES in the law block and shares ACTIVATE_GOAL_CONTEXT engine code. | third blind reading agrees: _ABSOLVE_PED_ALWAYS_FOR_FACTION"
}
```
