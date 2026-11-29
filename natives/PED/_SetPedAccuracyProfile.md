---
ns: PED
confidence: rage.tools exe-behaviour
---
## _SET_PED_ACCURACY_PROFILE

```c
// 0x9B68CBAF97FBC591
void _SET_PED_ACCURACY_PROFILE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD78C0",
 "calls": 619,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "the hash argument resolves to accuracy profile names: 0xFFEEF2B4 easyenemy, 0xB11A4EBA mediumenemy, 0xBE81B3F3 hardenemy, 0x34DDC967 defaultaccuracyprofile_max, 0x09AE7BAD defaultaccuracyprofile_min (joaat checked), and the hash the handler special-cases, 0x4DB86AC8, is perfectaccuracy: CPed (0x94821659) -> component 0x1452da260, +0x1808 = profile hash, +0x15D0 bit 0x8000 set only for perfectaccur"
}
```
