---
ns: LAW
aliases: ["_CLEAR_PED_WANTED_FOR_JURISDICTION"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CLEAR_PED_LAW_JURISDICTION

```c
// 0x0E31A388B1913533
void _CLEAR_PED_LAW_JURISDICTION(Ped p0, Hash jurisdiction);
```

## Parameters
* **p0**:
* **jurisdiction**:

## Research
```json
{
 "rva": "0x03E831F0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ped + hash; scripts pass hash(\"law\") then 0 after CLEAR_PLAYER_WANTED_LEVEL/_ABSOLVE_PED_CRIMES. Handler resets per-ped record fields; exact noun a guess. | third blind reading agrees: _CLEAR_PED_LAW_RECORD"
}
```
