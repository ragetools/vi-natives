---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_CREATE_SCRIPT_ID

```c
// 0x7BF16C28C4E2235D
Any _TELEMETRY_CREATE_SCRIPT_ID(int p0, Any p1, Any p2, BOOL p3);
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
 "rva": "0x044CAAF0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_TELEMETRY_CREATE_SCRIPT_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (threadId, unused, unused, unused) -> int64: 141993fd0 thread record 144f61f30, if state +0x344 != 7 calls its vfunc +0x30, 141994040 packs 8 bytes; the one script stores the value in event field 4 via 0xBA77 (GET_ID_OF_THIS_THREAD passed); sorts before 0x4B19"
}
```
