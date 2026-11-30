---
ns: LAW
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_LAW_FACTION_OF_PED

```c
// 0x9AB9EA8A6F0865EC
int _GET_LAW_FACTION_OF_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C1AC50",
 "calls": 50,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "145daa490: ped +0x9c -> law component (144f68b80, shared with GET_MAX_WANTED_LEVEL) +0xcc00 -> faction id, 0 for a null ped; scripts feed the result straight into _CLEAR_PED_CRIMES_FOR_FACTION. | third blind reading agrees: _GET_PED_CURRENT_LAW_FACTION"
}
```
