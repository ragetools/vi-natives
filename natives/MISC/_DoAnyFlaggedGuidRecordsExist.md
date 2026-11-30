---
ns: MISC
aliases: ["_DO_ANY_INVENTORY_ITEMS_HAVE_FLAG"]
confidence: rage.tools estimate low
---
## _DO_ANY_FLAGGED_GUID_RECORDS_EXIST

```c
// 0x9CF6E8769F46145F
BOOL _DO_ANY_FLAGGED_GUID_RECORDS_EXIST();
```

## Return value

## Research
```json
{
 "rva": "0x04A80BD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_DO_ANY_FLAGGED_GUID_RECORDS_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "No arguments; walks the inventory record pool DAT_14a922ec8 (entries with +0x50 == 1), turns each record guid into a key (145258940, shared with _IS_VALID_GUID) and probes the content map DAT_14a922c10; one story script blocks an action when it returns true."
}
```
