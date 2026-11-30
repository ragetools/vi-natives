---
ns: PED
aliases: ["IS_SCRIPT_FLAG_SET"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _IS_RELATIONSHIP_GROUP_ADDED

```c
// 0xC74F6C5C007FC0BC
BOOL _IS_RELATIONSHIP_GROUP_ADDED(Hash groupHash);
```

## Parameters
* **groupHash**:

## Return value

## Research
```json
{
 "rva": "0x04BD21D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Calls the same function as _IS_REGISTERED_RELATIONSHIP_GROUP: hash-bucket lookup in the relationship-group registry DAT_14a9e9058, true when the key is present. One native.cs wrapper passes a dereferenced hash. | adjudicated (B)"
}
```
