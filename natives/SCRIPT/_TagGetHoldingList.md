---
ns: SCRIPT
confidence: rage.tools exe-ghidra-medium
---
## _TAG_GET_HOLDING_LIST

```c
// 0x0556C8FC52328DC2
Hash _TAG_GET_HOLDING_LIST(int tag);
```

## Parameters
* **tag**:

## Return value

## Research
```json
{
 "rva": "0x04466880",
 "calls": 78,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(tag) -> 141e02a90(mgr,&out,tag,script) returns the list hash holding the tag; scripts pass it to _TAG_GET_LIST_HASHES and compare _TAG_GET_NAME_OF_ENTITY results' lists to constant hashes.",
 "estimate": "SCRIPT::_TAG_GET_HOLDING_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag) -> int via 145c14080 -> 141e02a90(mgr, &out, tag, script): the list hash containing the tag; scripts pass it to _TAG_GET_LIST_HASHES and compare the list of _TAG_GET_NAME_OF_ENTITY(e) with 0xDE78E015; 0x2628 uses the same 141e02a90; operation solid, word chosen to sort after HASHES_OF_LIST_IN_SCOPE"
}
```
