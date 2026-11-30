---
ns: PED
aliases: ["_ENABLE_PED_SCRIPT_FLAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ENABLE_PED_AMBIENT_LOOK_AT

```c
// 0xED711D804A7D349C
void _ENABLE_PED_AMBIENT_LOOK_AT(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x044BDD00",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Atomically clears bit 0x20 of a ped component flag (+0x1558) when toggle true, sets it when false; used around cutscene/look-at clears. | third blind reading agrees: _ENABLE_PED_AMBIENT_LOOK_AT"
}
```
