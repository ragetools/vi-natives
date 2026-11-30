---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_ANY_ITEM_WITH_GUID

```c
// 0xE309996C4B25D9CB
BOOL _GET_IS_ANY_ITEM_WITH_GUID(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A837E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_ANY_ITEM_WITH_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "2-cell System.Guid hashed by 145258940 (the guid helper), true when the key is present in hash map DAT_14a922ce8/cf0; vehicleracing stores the result in a byte from Method_14() of a guid holder."
}
```
