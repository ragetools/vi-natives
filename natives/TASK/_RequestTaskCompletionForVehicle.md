---
ns: TASK
confidence: rage.tools estimate low
---
## _REQUEST_TASK_COMPLETION_FOR_VEHICLE

```c
// 0xBC9EDC58F7E8F587
void _REQUEST_TASK_COMPLETION_FOR_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D570",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "TASK::_REQUEST_TASK_COMPLETION_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> vehicle task component 144fe39f0 +0x78, task 0x1dd (1408a3b20): sets bit 0x100 of +0x320 once; called after 0xE78C has held for 20 s, or after 7 s; sorts below REQUEST_VEHICLE_ASSET"
}
```
