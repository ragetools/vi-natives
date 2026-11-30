---
ns: PED
aliases: ["_REMOVE_PERSCHAR_PED"]
confidence: rage.tools estimate low
---
## _REMOVE_PED_RESTRICTED_OUTFIT_ITEMS

```c
// 0x115D54F1C14FDA93
BOOL _REMOVE_PED_RESTRICTED_OUTFIT_ITEMS(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8F280",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_REMOVE_PED_RESTRICTED_OUTFIT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "ped counterpart of 0xE5F1: same 3-hash category list removed from the ped (1427ab720) or, for a perschar, from its stored collection then refreshed (1427c6390); scripts call it on Lucia when 0xEF64(ped,0x00636E10)"
}
```
