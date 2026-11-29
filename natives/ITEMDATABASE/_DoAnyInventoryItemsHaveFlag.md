---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _DO_ANY_INVENTORY_ITEMS_HAVE_FLAG

```c
// 0x9CF6E8769F46145F
BOOL _DO_ANY_INVENTORY_ITEMS_HAVE_FLAG();
```

## Return value

## Research
```json
{
 "rva": "0x04A80BD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_DO_ANY_INVENTORY_ITEMS_HAVE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: walks the inventory record pool DAT_14a922ec8 (entries with +0x50 == 1), turns each record's guid (+0x8) into a key (145258940) and looks it up in the content map DAT_14a922c08/c10, true when an entry has +0x5a bit 0x40; a story script bails out when it is true; must sort below 0xE5FF (DO_VOLUMES_); the flag's meaning is open"
}
```
