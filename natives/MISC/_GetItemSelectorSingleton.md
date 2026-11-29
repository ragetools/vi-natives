---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ITEM_SELECTOR_SINGLETON

```c
// 0xB89BC0616F45DACC
Any _GET_ITEM_SELECTOR_SINGLETON();
```

## Return value

## Research
```json
{
 "rva": "0x044CC260",
 "calls": 11,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_ITEM_SELECTOR_SINGLETON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ()->object: FUN_145bdcbc0 ensures script class 0xDA7C2A51027CAE27 is registered (FUN_145bdcdb0 -> FUN_141c03370) and returns the shared refcounted instance DAT_149e24bf0; scripts then call type_DA7C2A51027CAE27.Method_9/3/5/6(delegate)/2; class purpose unknown (co-called with _ITEMDATABASE_IS_KEY_VALID)"
}
```
