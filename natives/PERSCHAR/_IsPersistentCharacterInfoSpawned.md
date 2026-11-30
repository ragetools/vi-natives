---
ns: PERSCHAR
aliases: ["IS_PERSCHAR_ALLOWED_TO_SPAWN"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PERSISTENT_CHARACTER_INFO_SPAWNED

```c
// 0x16DF3E8BC4D96160
BOOL _IS_PERSISTENT_CHARACTER_INFO_SPAWNED(Hash persCharHash);
```

## Parameters
* **persCharHash**:

## Return value

## Research
```json
{
 "rva": "0x04BD1ED0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Perschar info by hash (FUN_144fcd1c0) -> +0x158 object byte +0x12: the same field 0x39740738427EBD93 reads through a perschar index; scripts pick a zero delay when true, else 5000 ms. | third blind reading agrees: _IS_PERSISTENT_CHARACTER_SPAWNED_BY_HASH"
}
```
