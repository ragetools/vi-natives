---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_SPORTS_PED_ENABLED

```c
// 0xFFE64C367C8FF442
void _SET_SPORTS_PED_ENABLED(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A913F0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, bool): ped component 0x20043 +0x14 bit 8 set/cleared (notify 0x28), creating the component when enabling; clears a held object ref at +0x3d8; called on the player with 1 at activity start and 0 at cleanup next to _SET_SPORTS_PED_CONTROL_SCALE | third blind reading agrees: _SET_SPORTS_PED_ENABLED"
}
```
