---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _REMOVE_CONFLICTING_OUTFIT_COLLECTION_ITEMS

```c
// 0x24B7F84B4D189D25
void _REMOVE_CONFLICTING_OUTFIT_COLLECTION_ITEMS(int outfitCollection, Any items);
```

## Parameters
* **outfitCollection**:
* **items**:

## Research
```json
{
 "rva": "0x03E8EF60",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "rejects collection -1 like the outfit-collection natives, copies non-zero hashes of the script array and passes them to 1427ca3e0, the remover _REMOVE_OUTFIT_COLLECTION_ITEM also reaches; scripts call it on two collections with one list | blind second reading: _REMOVE_BULK_OUTFIT_COLLECTION_ITEMS"
}
```
