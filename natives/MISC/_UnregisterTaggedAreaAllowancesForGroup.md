---
ns: MISC
confidence: rage.tools estimate low
---
## _UNREGISTER_TAGGED_AREA_ALLOWANCES_FOR_GROUP

```c
// 0x3CC4845128E435CF
void _UNREGISTER_TAGGED_AREA_ALLOWANCES_FOR_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C1AA20",
 "calls": 207,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_UNREGISTER_TAGGED_AREA_ALLOWANCES_FOR_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "143c1c290: manager 0x9c removes every hash-list entry of the requester (the list 0x9347 adds to); scripts pass GET_HASH_OF_THIS_SCRIPT_NAME or a tag after _CLEAR_SCRIPT_AREA_EVENT_TRIGGER."
}
```
