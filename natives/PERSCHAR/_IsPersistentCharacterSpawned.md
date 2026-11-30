---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_PERSISTENT_CHARACTER_SPAWNED

```c
// 0x39740738427EBD93
BOOL _IS_PERSISTENT_CHARACTER_SPAWNED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1F30",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Perschar handle (SharedBy60 perschar resolver) -> info +0x50 -> +0x158 byte +0x12; scripts pass _QUERY_PERSCHAR_INDEX_FROM_HASH(\"peggy\") before HAS_ENTITY_CLEAR_LOS_TO_ENTITY on its ped. Sorts before _IS_PERSISTENT_CHARACTER_VALID. | third blind reading agrees: _IS_PERSISTENT_CHARACTER_SPAWNED"
}
```
