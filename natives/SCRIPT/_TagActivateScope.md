---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_ACTIVATE_SCOPE

```c
// 0x75549F1970AC6ACD
void _TAG_ACTIVATE_SCOPE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04465BB0",
 "calls": 2222,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "141b9ca80 -> 141b9cc40(mgr, scope, flags): adds the scope to the current script's active scope list (+0x10, count +0xc, 8-byte entries hash/flag) if 1429eebb0 does not find it, then queues the per-type flag request (142a19690); the inverse of shipped _TAG_DEACTIVATE_SCOPE (0x30A1, removes from the same list); scopes 'Intro', 'Outro', 'main', 'cleanup'"
}
```
