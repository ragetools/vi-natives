---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_DEACTIVATE_ALL_SCOPES

```c
// 0xF94AB967EDC72EF0
void _TAG_DEACTIVATE_ALL_SCOPES(BOOL p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044661B0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(bool, bool) -> 1444780a0 -> 142a1c190: for the current script record moves every entry of the active scope list (+0xc count) into the pending list (+0x1c) and zeroes it, then if either bool flushes (142a19910); the all-scopes form of shipped _TAG_DEACTIVATE_SCOPE (scope, bool, bool), the next handler"
}
```
