---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SYNC_GET_DATA_ARRAY_BY_HASH

```c
// 0xE88811CD02DE54CE
BOOL _SYNC_GET_DATA_ARRAY_BY_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04465430",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "SCRIPT::_SYNC_GET_DATA_ARRAY_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &out) -> bool: 142b22f60 looks the hash up in sorted table 0x147bd5be8/bf0 (0x90-byte records, 1414d9d20, as x12's 0x0BBF) and copies entries via 142b22fa0; placeholder"
}
```
