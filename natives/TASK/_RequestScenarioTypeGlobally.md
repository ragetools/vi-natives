---
ns: TASK
confidence: rage.tools estimate low
---
## _REQUEST_SCENARIO_TYPE_GLOBALLY

```c
// 0x27E79D1ED3E8D4CB
void _REQUEST_SCENARIO_TYPE_GLOBALLY(int p0, int p1, unsigned int p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044611D0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "TASK::_REQUEST_SCENARIO_TYPE_GLOBALLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int, int, bool, bool): 1429e7ec0 on the scenario request manager 140a54d90 (the one _REQUEST_SCENARIO_TYPE_FOR_PED submits to); script passes (0xA4BFC17A, p1, 0x7FFFFFFF, 0, 0); bracket _REQUEST_SCENARIO_TYPE_FOR_PED..0xC1D3 forces REQUEST_SCENARIO_TYPE_[G-S]"
}
```
