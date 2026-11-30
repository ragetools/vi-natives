---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _TRACK_GET_PRIORITY_OF_ROUTE

```c
// 0x8C17104C8C667C32
BOOL _TRACK_GET_PRIORITY_OF_ROUTE(int track, Hash route, Any* outValue);
```

## Parameters
* **track**:
* **route**:
* **outValue**:

## Return value

## Research
```json
{
 "rva": "0x04A96150",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Same track map; finds the route whose +0x2c equals the hash and writes its int +0x34 (the field 0x8C3B reads by index); returns found. | blind second reading: _TRACK_GET_PRIORITY_OF_ROUTE"
}
```
