---
ns: MISC
confidence: rage.tools estimate low
---
## _UNREGISTER_TAGGED_AREA_ALLOWANCES_FOR_PED

```c
// 0x52A5345C81531C7F
void _UNREGISTER_TAGGED_AREA_ALLOWANCES_FOR_PED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1AA70",
 "calls": 323,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_UNREGISTER_TAGGED_AREA_ALLOWANCES_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1c240: for a nonzero requester hash gets manager 0x1452005b0(0x9c) and removes every entry of that requester; scripts pass GET_HASH_OF_THIS_SCRIPT_NAME at cleanup; pairs with 0x7BC0 (requester, entity). Exact noun a guess."
}
```
