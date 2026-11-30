---
ns: PED
aliases: ["CHANGE_PED_COMBAT_STYLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _CHANGE_PED_DEFERRED_VALUE

```c
// 0x86791FDDB8F1D6FA
void _CHANGE_PED_DEFERRED_VALUE(Ped p0, Any value, BOOL p2);
```

## Parameters
* **p0**:
* **value**:
* **p2**:

## Research
```json
{
 "rva": "0x04BC7530",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, value, bool): 144beed80 only pushes {ped handle, 8-byte value, bool} into a 16-entry ring buffer at 146d31698 for later processing; what consumes it is not read, so neither COMBAT_STYLE nor ENERGY is shown; one native.cs wrapper call; sorts before CHANGE_PED_STAMINA | third blind reading agrees: _CHANGE_PED_OUTFIT_DEFERRED"
}
```
