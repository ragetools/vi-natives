---
ns: NETWORK
confidence: rage.tools estimate low
---
## _GET_STORE_ITEM_INFO

```c
// 0x30B2B1F2CA2DFA11
BOOL _GET_STORE_ITEM_INFO(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04C13C60",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "NETWORK::_GET_STORE_ITEM_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, struct*) -> online manager DAT_14aad5e08 lookup (1440ebad0) fills four strings and -1 float defaults, then 144c1eed0 copies them into the script struct; gamemodes rejects an entry when it fails."
}
```
