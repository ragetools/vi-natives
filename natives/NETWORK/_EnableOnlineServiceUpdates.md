---
ns: NETWORK
confidence: rage.tools estimate low
---
## _ENABLE_ONLINE_SERVICE_UPDATES

```c
// 0xC3144654613674A9
void _ENABLE_ONLINE_SERVICE_UPDATES(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C13020",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_ENABLE_ONLINE_SERVICE_UPDATES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bool -> 141c09640: stores byte DAT_14aad5eaa (inside the online manager DAT_14aad5e08 that 0x895D/0x30B2 read) and, when switched on, 1440ec4b0 checks the local player and writes value 0x4b1 of DAT_14aad4500 (1456be3e0); shared calls 0 at the start and 1 at the end of a flow; between 0x942D and 0x63F2; noun a guess"
}
```
