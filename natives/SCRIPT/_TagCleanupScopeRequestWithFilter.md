---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_CLEANUP_SCOPE_REQUEST_WITH_FILTER

```c
// 0x3DB3E6ECD04CD1B6
void _TAG_CLEANUP_SCOPE_REQUEST_WITH_FILTER(int p0, int p1, Any p2, Any p3, Any p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04466030",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "1444788d0: builds the std::function filter as _TAG_ACTIVATE_SCOPE_WITH_FILTER and calls scope job 142a19690 with the caller's flags unchanged (no mode bit added). Filter variant of 0x5DC9. | blind second reading: _TAG_CLEANUP_SCOPE_PEDS_WITH_FILTER"
}
```
