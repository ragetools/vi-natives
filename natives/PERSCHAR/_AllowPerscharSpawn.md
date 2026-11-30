---
ns: PERSCHAR
aliases: ["_ALLOW_PERSCHAR_POPULATION"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ALLOW_PERSCHAR_SPAWN

```c
// 0x22C463A247D0F0B6
void _ALLOW_PERSCHAR_SPAWN(Hash perschar);
```

## Parameters
* **perschar**:

## Research
```json
{
 "rva": "0x04BC67A0",
 "calls": 217,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Clears flag byte +0x1a0 of the perschar record and recursively of its children; scripts call it before PERSCHAR._ENABLE_PERSISTENT_CHARACTER with the perschar hash. | third blind reading agrees: _ALLOW_PERSCHAR_SPAWN_BY_HASH"
}
```
