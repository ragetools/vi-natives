---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _UNREGISTER_INTERACTION_CANCEL_CALLBACK

```c
// 0xC0AA44A215CB8933
void _UNREGISTER_INTERACTION_CANCEL_CALLBACK(int interaction, Any* callback);
```

## Parameters
* **interaction**:
* **callback**:

## Research
```json
{
 "rva": "0x0450A610",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_1419e7180: class 0xD5CBB7E8 manager, removes the matching 12-byte delegate from list +0x8e0/+0x8e4/+0x8e8 (same matcher as _UNREGISTER_INTERACTION_ON_USE_END); called beside _UNREGISTER_INTERACTION_ON_TRIGGERED. | blind second reading: _UNREGISTER_ENTITY_INTERACTION_CALLBACK"
}
```
