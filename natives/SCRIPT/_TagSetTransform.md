---
ns: SCRIPT
aliases: ["_TAG_SET_MODEL_HIDE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TAG_SET_TRANSFORM

```c
// 0x0570E526EFE38435
BOOL _TAG_SET_TRANSFORM(Hash tag, Hash source);
```

## Parameters
* **tag**:
* **source**:

## Return value

## Research
```json
{
 "rva": "0x04468560",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(hash, hash) bool called next to REGISTER_PED/SET_VOLUME in setup. Shares transform and SET_VOLUME helpers with GET_TRANSFORM. Noun guessed. | third blind reading agrees: _TAG_SET_TRANSFORM"
}
```
