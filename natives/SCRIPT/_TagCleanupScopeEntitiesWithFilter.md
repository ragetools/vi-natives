---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER

```c
// 0x8AA8F2901B2AADEC
void _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER(unsigned int p0, int p1, Any p2, Any p3, Any p4, Any p5);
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
 "rva": "0x04465E30",
 "calls": 329,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "144479030 -> 141c333b0: sets flags[6]=1 (entity mode) and runs scope job 142a19690 with the std::function filter built as in _TAG_ACTIVATE_SCOPE_WITH_FILTER. Scripts call it before _TAG_FLUSH_DEACTIVATED_SCOPES. | blind second reading: _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER"
}
```
