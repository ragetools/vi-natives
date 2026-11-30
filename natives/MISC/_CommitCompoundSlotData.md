---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _COMMIT_COMPOUND_SLOT_DATA

```c
// 0x80FBAA671CCD5F19
BOOL _COMMIT_COMPOUND_SLOT_DATA(Hash compound, int slot, Any* data);
```

## Parameters
* **compound**:
* **slot**:
* **data**:

## Return value

## Research
```json
{
 "rva": "0x03C06780",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "142afaad0: compound record +0x38 (slot 0) / +0x48 (slot 1), copies {u64,byte,byte} from data, false for other slots; write twin of 5C9C (scripts read with 5C9C, OR a flag, write back with this) | blind second reading: _COMMIT_TERRITORY_SLOT_DATA"
}
```
