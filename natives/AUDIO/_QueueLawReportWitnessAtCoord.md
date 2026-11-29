---
ns: AUDIO
confidence: rage.tools estimate low
---
## _QUEUE_LAW_REPORT_WITNESS_AT_COORD

```c
// 0xF625BBF071B1E61D
BOOL _QUEUE_LAW_REPORT_WITNESS_AT_COORD(Entity p0, Vector3 p1, int p2, int p3);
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
 "rva": "0x04BF7950",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "AUDIO::_QUEUE_LAW_REPORT_WITNESS_AT_COORD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, coords, hash, kind) -> bool: like D9C0 but other builders (142468e30..) taking the ped first and flag 1; a script tests the result before acting; 'witness' is a guess"
}
```
