---
ns: SCRIPT
confidence: rage.tools exe-ghidra-consensus
---
## _TAG_CLEANUP_SCOPE_ENTITIES

```c
// 0x83B0DF0FFCBE9C28
void _TAG_CLEANUP_SCOPE_ENTITIES(Hash scope, int flags);
```

## Parameters
* **scope**:
* **flags**:

## Research
```json
{
 "rva": "0x04465EA0",
 "calls": 878,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "14591dca0 -> 141c333b0: flags[6]=1 then 142a19690 with no filter; mode-1 workers release the scope's entities. 878 sites: ACTIVATE_SCOPE, 0xD5CD, this (scope, 4 byte flags), FLUSH_DEACTIVATED_SCOPES. | blind second reading: _TAG_CLEANUP_SCOPE_ENTITIES"
}
```
