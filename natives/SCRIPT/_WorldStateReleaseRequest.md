---
ns: SCRIPT
aliases: ["_UNREGISTER_WORLD_STATE_REQUEST"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _WORLD_STATE_RELEASE_REQUEST

```c
// 0x684AEED2590D8249
void _WORLD_STATE_RELEASE_REQUEST(Hash worldState, int requesterId);
```

## Parameters
* **worldState**:
* **requesterId**:

## Research
```json
{
 "rva": "0x03CD9FC0",
 "calls": 102,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "World state found by the lookup _WORLD_STATE_IS_VALID shares; 0x141bf2130 removes the 0x14-byte entry whose id matches, clears the active id if it was that one and re-picks the highest-priority entry; scripts pass GET_HASH_OF_THIS_SCRIPT_NAME. | adjudicated (A)"
}
```
