---
ns: NETWORK
confidence: rage.tools estimate low
---
## _NETWORK_ACTIVITY_REPORT_RESULT

```c
// 0x58BECE7D02A750A7
void _NETWORK_ACTIVITY_REPORT_RESULT(int p0, Any p1, BOOL p2, Any p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04C14700",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_ACTIVITY_REPORT_RESULT",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, int, int, int) -> looks the hash up in the activity registry DAT_14aae3810 and only logs when missing (body stripped); story000 calls it with 0x4EF9B888 at the bil finale, the hash 0x7C2B sets."
}
```
