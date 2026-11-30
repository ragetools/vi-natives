---
ns: NETWORK
confidence: rage.tools exe-ghidra-consensus
---
## _NETWORK_SPAWN_CONFIG_SET_LIMIT_VOLUME

```c
// 0x80B8CBB6ACCA7A53
void _NETWORK_SPAWN_CONFIG_SET_LIMIT_VOLUME(int volume);
```

## Parameters
* **volume**:

## Research
```json
{
 "rva": "0x04C15A10",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Resolves the volume (class 0x2a72c62b), builds a volume entry with flag byte 1 and stores it at spawn config +0x28108; shares the volume-entry helpers with _NETWORK_SPAWN_CONFIG_ADD_VOLUME; script passes its last config field f_94. The role (limit) is a guess. | blind second reading: _NETWORK_SPAWN_CONFIG_SET_MAIN_VOLUME"
}
```
