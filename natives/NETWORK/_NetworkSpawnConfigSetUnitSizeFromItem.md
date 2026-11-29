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
 "estimate_evidence": "confidence:low: (64-bit item key) -> 143243bd0 searches the item list DAT_149a631e8 (offsets into DAT_14ab83ec0) for +0x20 == key and stores its model bounds (max-min, 144e9e090) at +0x7e0; the script uses it instead of 0x6C9D when no player is given"
}
```
