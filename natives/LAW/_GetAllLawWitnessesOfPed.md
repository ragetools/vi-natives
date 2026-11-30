---
ns: LAW
confidence: rage.tools exe-ghidra-medium
---
## _GET_ALL_LAW_WITNESSES_OF_PED

```c
// 0x920EFDFEADD08B9C
void _GET_ALL_LAW_WITNESSES_OF_PED(Ped p0, int itemset);
```

## Parameters
* **p0**:
* **itemset**:

## Research
```json
{
 "rva": "0x03E84950",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves ped, checks it via the ARE_WITNESSES_ACTIVE core under the witness lock, collects up to min(10, 256-size) witness entities into the itemset (GET_ENTITY_ALBEDO/itemset helper). Script loops the itemset calling 3084(entity, player).",
 "estimate": "LAW::_GET_ALL_LAW_WITNESSES_OF_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, itemset): 143eb36c0 collects up to min(10, 256-size) entities under global lock 14751ad38 and appends them to the itemset; script then calls 3084(item, player)"
}
```
