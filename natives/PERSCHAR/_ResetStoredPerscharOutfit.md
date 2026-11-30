---
ns: PERSCHAR
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_STORED_PERSCHAR_OUTFIT

```c
// 0xA70D7ED4A603BE28
BOOL _RESET_STORED_PERSCHAR_OUTFIT(Hash perscharHash, Hash outfit, Any* outValue);
```

## Parameters
* **perscharHash**:
* **outfit**:
* **outValue**:

## Return value

## Research
```json
{
 "rva": "0x03E8FB10",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "writes a default value to out, finds the collection stored for (perschar, outfit slot) (1427c30e0) and, if any, copies it back (1427c4bb0, shared with _COPY_OUTFIT_COLLECTION_TO_PERSCHAR_OUTFIT) and releases it; scripts loop over outfit slot hashes | blind second reading: _RESET_TO_PERSCHAR_OUTFIT"
}
```
