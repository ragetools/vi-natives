---
ns: PLAYER
aliases: ["_UNREGISTER_INTERACTION_ON_USE_SUCCEEDED"]
confidence: rage.tools exe-ghidra-consensus
---
## _UNREGISTER_INTERACTION_ON_USE_COMPLETED

```c
// 0x85D46A373AFC11FC
void _UNREGISTER_INTERACTION_ON_USE_COMPLETED(int interaction, Any* callback);
```

## Parameters
* **interaction**:
* **callback**:

## Research
```json
{
 "rva": "0x0450A890",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_145a6ef80: removes the matching delegate from list +0x888/+0x88c/+0x890 that 0x738C appends to; scripts call it after _ON_TRIGGERED and 0x9CC6, before _UNREGISTER_STANDALONE_INTERACTION. | blind second reading: _UNREGISTER_INTERACTION_ON_USE_CANCELLED"
}
```
