---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_BLOCK

```c
// 0x6A0BD979BF17687F
BOOL _SYNC_GET_DATA_BLOCK(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04465560",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_BLOCK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int, &out) -> bool: 14447b210 (0 -> false) -> 142b23870, same module; called after the 0xD0D3 active-hash check; placeholder"
}
```
