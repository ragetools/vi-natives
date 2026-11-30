---
ns: MISC
aliases: ["_GET_PERSCHAR_PED_FROM_ID"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PERSCHAR_FROM_INDEXED_ITEM

```c
// 0xBD9503EBA72EEA97
Entity _GET_PERSCHAR_FROM_INDEXED_ITEM(int item);
```

## Parameters
* **item**:

## Return value

## Research
```json
{
 "rva": "0x03E86C90",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "item -> 14266d670 record (type check 0x830b8272) and copies the 2-cell handle at +0xb8; scripts loop GET_INDEXED_ITEM_IN_ITEMSET after _GET_PERSCHARS_IN_ITEMSET and pass the result to _IS_PERSISTENT_CHARACTER_VALID; sits after _GET_PED_FROM_INDEXED_ITEM.",
 "estimate": "PERSCHAR::_GET_PERSCHAR_PED_FROM_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int -> 14266d670 record +0xb8 -> 14512af20 entity handle (2 cells); scripts use it with itemsets and _GET_PERSCHAR_PED_INDEX"
}
```
