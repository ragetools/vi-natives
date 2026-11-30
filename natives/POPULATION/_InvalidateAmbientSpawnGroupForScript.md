---
ns: POPULATION
aliases: ["_INVALIDATE_SCRIPT_STATE_HASH"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _INVALIDATE_AMBIENT_SPAWN_GROUP_FOR_SCRIPT

```c
// 0x72B00F2F7F2ACB0B
void _INVALIDATE_AMBIENT_SPAWN_GROUP_FOR_SCRIPT(Hash scriptHash);
```

## Parameters
* **scriptHash**:

## Research
```json
{
 "rva": "0x04BCF260",
 "calls": 103,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Same spawn-group storage helper with container index 0; called with the script's own program hash at start and a 100s timer. | third blind reading agrees: _INVALIDATE_SCRIPT_SPAWN_GROUP"
}
```
