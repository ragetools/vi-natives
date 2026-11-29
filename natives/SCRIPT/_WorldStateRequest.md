---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _WORLD_STATE_REQUEST

```c
// 0xAAFE785D7DF794DE
BOOL _WORLD_STATE_REQUEST(unsigned int p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CDA010",
 "calls": 74,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_WORLD_STATE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, script hash, hash a, hash b) -> bool: FUN_1417ebf80 finds the hash in DAT_14a9516a8/b0 and FUN_141df8350 records (a, b) for the requesting script with priority 5 after the 1438043f0 check; scripts pass GET_HASH_OF_THIS_SCRIPT_NAME and state hashes 0x13FED386/0xA8B51859; 74 calls, used next to REQUEST_IPL_HASH"
}
```
