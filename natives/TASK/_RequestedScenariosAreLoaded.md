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
 "estimate_evidence": "Scans the scenario point manager 14ab5d000 groups (+0x2940/+0x2948); false if any entry with level >= arg is not resident (state 5); script calls it with 0 and retries on a timer"
}
```
