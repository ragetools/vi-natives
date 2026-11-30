---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _QUERY_DATA_ITEM_RELEASE_MODEL

```c
// 0xFA3EA7E79BDE845D
void _QUERY_DATA_ITEM_RELEASE_MODEL(Hash item);
```

## Parameters
* **item**:

## Research
```json
{
 "rva": "0x04504790",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Releases the record's model (+0) through the SET_MODEL_AS_NO_LONGER_NEEDED path and its linked model; scripts call it when cancelling or after the objects were created, pairing 0xDF53.",
 "estimate": "MISC::_QUERY_DATA_ITEM_RELEASE_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash) -> void: FUN_144514910 calls FUN_144482280(record +0 model), the release of what 0xDF53 requests; scripts call it while deleting the peds and objects they made; RELEASE < REQUEST keeps handler order"
}
```
