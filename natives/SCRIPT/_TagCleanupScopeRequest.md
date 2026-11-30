---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_CLEANUP_SCOPE_REQUEST

```c
// 0x5DC95A285DF53D4D
void _TAG_CLEANUP_SCOPE_REQUEST(Hash scope, int flags);
```

## Parameters
* **scope**:
* **flags**:

## Research
```json
{
 "rva": "0x044660A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "144478720 -> 142a19690(mgr, scope, flags) directly, caller's flags as given; scripts pass zeroed flags after 0x8AA8 and before _TAG_RELEASE_GROUP. | blind second reading: _TAG_CLEANUP_SCOPE_PEDS"
}
```
