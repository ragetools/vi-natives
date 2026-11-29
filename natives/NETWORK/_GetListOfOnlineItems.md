---
ns: NETWORK
confidence: rage.tools estimate low
---
## _GET_LIST_OF_ONLINE_ITEMS

```c
// 0x2721C52BC1154ECB
BOOL _GET_LIST_OF_ONLINE_ITEMS(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C134F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "NETWORK::_GET_LIST_OF_ONLINE_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script array*) -> status: 144c1fdb0: slot 2 of manager DAT_14aae3b68 (143242490); 1 busy, 2 not ready, else 3 and appends one 8-byte entry per item (143d9a150/144c1f020) to the array; gamemodes polls it with 0x895D (both != 1) and tests == 3 with a non-empty array; 0x942D refreshes the same manager; noun a guess"
}
```
