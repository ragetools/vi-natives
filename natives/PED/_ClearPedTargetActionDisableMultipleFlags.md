---
ns: PED
aliases: ["_CLEAR_PED_TARGET_ACTION_DISABLE_FLAGS"]
confidence: rage.tools exe-ghidra-medium
---
## _CLEAR_PED_TARGET_ACTION_DISABLE_MULTIPLE_FLAGS

```c
// 0x0C6A7F2CD96BA89A
void _CLEAR_PED_TARGET_ACTION_DISABLE_MULTIPLE_FLAGS(Ped p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC8510",
 "calls": 63,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, int array): clears every listed bit of the +0x620 target-action disable set that SET/CLEAR_PED_TARGET_ACTION_DISABLE_FLAG write; the plural ..._FLAGS sorts before ..._FLAG (prefix rule) but the handler follows it, so the noun diverges earlier"
}
```
