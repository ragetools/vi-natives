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
 "estimate_evidence": "confidence:low: (hash, int, int, int) -> 14220f6c0: looks the hash up in registry DAT_14aae3810 (0x10-byte entries, +0x18) and only logs (1402675a0, 0x146843080, 0xfe) when it is missing: the body is stripped in this build; scripts pass (0x4EF9B888, -1, 1, -1); after the metrics and before NETWORK_ARE_HANDLES_THE_SAME, where RDR's NETWORK_ACTIVITY_* sort; noun a guess"
}
```
