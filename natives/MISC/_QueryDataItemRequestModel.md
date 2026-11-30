---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _QUERY_DATA_ITEM_REQUEST_MODEL

```c
// 0xDF53BC95D788C9F5
void _QUERY_DATA_ITEM_REQUEST_MODEL(Hash item);
```

## Parameters
* **item**:

## Research
```json
{
 "rva": "0x045047E0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Requests the record's model (+0) through the REQUEST_MODEL/_REQUEST_MODEL_ASYNC path plus its linked model; scripts call it right after REQUEST_MODEL and then poll 0x6123.",
 "estimate": "MISC::_QUERY_DATA_ITEM_REQUEST_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (item hash) -> void: FUN_1445148f0 calls FUN_1419477f0(record +0 model) = FUN_141947800(model, 0), a model request; scripts call it right after REQUEST_MODEL of the ped model and then poll 0x6123; the QUERY_ prefix comes only from 0xD4CB's bracket"
}
```
