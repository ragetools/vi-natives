---
ns: WEAPON
aliases: ["_IS_PED_CURRENT_WEAPON_HOLSTERED"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_PED_CURRENT_WEAPON_SILENCED

```c
// 0x272EFAD142263DCA
BOOL _IS_PED_CURRENT_WEAPON_SILENCED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89310",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped weapon manager +0x1410 current weapon instance, flag +0x11c8 bit 3; scripts: IS_PED_SHOOTING && !X && IS_PED_ARMED -> loud-shot reaction, i.e. a suppressor test; official GTA V name, (Ped)->BOOL, sorts in the window"
}
```
