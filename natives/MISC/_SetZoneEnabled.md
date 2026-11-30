---
ns: MISC
aliases: ["_SETUP_SCRIPT_THREAD_PAUSED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ZONE_ENABLED

```c
// 0x16D61BD21189FA24
void _SET_ZONE_ENABLED(int zone, BOOL toggle);
```

## Parameters
* **zone**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E921F0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Resolves an id through a registry, then adds or removes its 16-byte key in a hash set depending on the toggle. Shape fits SET_ZONE_ENABLED(int, BOOL); weakly confirmed. | third blind reading agrees: SET_ZONE_ENABLED"
}
```
