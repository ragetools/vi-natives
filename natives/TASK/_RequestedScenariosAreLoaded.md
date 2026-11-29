---
ns: TASK
confidence: rage.tools estimate low
---
## _REQUESTED_SCENARIOS_ARE_LOADED

```c
// 0x24275406D0F56DF7
BOOL _REQUESTED_SCENARIOS_ARE_LOADED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044612E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "TASK::_REQUESTED_SCENARIOS_ARE_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> bool: 1414b26d0 on the scenario point manager DAT_14ab5d000 scans its 0x110-byte groups at +0x2940/+0x2948; script calls it with 0 before using a perschar ped and retries on a 500 ms timer when false; bracket _REQUEST_THREAD_EXIT..0x6BD9, words invented"
}
```
