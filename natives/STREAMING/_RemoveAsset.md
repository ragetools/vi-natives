---
ns: STREAMING
confidence: rage.tools estimate low
---
## _REMOVE_ASSET

```c
// 0xE42A08FE3A4C3E6A
void _REMOVE_ASSET(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04460DC0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_REMOVE_ASSET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ptr to 16-byte asset ref): same key as 0x739C (145335670 + mix), 142b38190 releases the request; shared.cs func_90CE1A releases what func_90C301 requested with 0x739C; bracket .._REMOVE_SCENARIO_ASSET; noun follows 0x739C"
}
```
