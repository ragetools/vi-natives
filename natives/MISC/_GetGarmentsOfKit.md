---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_GARMENTS_OF_KIT

```c
// 0xE7622B4886266059
BOOL _GET_GARMENTS_OF_KIT(Any p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85850",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_GARMENTS_OF_KIT",
 "estimate_confidence": "low",
 "estimate_evidence": "Packed kit reference -> kit lookup 140065fb0, fills an out struct and a HashString[]; native.cs loops IncludedKit[] and concatenates the arrays; gamemodes tests IS_META_PED_USING_COMPONENT on results. Noun guessed."
}
```
