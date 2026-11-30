---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus-3
---
## _HAS_PED_ROBBERY_SITE_ROLE_FLAG_ANY_SITE

```c
// 0x6935E212F470F8EE
BOOL _HAS_PED_ROBBERY_SITE_ROLE_FLAG_ANY_SITE(Ped p0, int flagMask);
```

## Parameters
* **p0**:
* **flagMask**:

## Return value

## Research
```json
{
 "rva": "0x04469730",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "142e00840 loops every loaded robbery site DAT_14ab767f0, finds the ped in the site entity list (+0xf0/+0xf8, 1406e5ea0) and tests entry +0x18 & mask; scripts suppress a conversation when true for the player | third blind reading agrees: _HAS_PED_ROBBERY_STATUS_IN_ANY_SITE"
}
```
