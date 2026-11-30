---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_SPAWN_CONFIG_SET_UNIT_SIZE_FROM_ITEM

```c
// 0x086F87AEE620131E
void _NETWORK_SPAWN_CONFIG_SET_UNIT_SIZE_FROM_ITEM(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C15BA0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_SPAWN_CONFIG_SET_UNIT_SIZE_FROM_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "Clears config +0x27948, then binary/linear-searches the item list (DAT_149a631e8) for +0x20 == key and stores the item model's bounds extent (max-min) as a 16-byte vector at spawn config +0x28120; script passes f_18 when non-default."
}
```
