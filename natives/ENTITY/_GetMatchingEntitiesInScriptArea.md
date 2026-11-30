---
ns: ENTITY
confidence: rage.tools exe-ghidra-adjudicated
---
## _GET_MATCHING_ENTITIES_IN_SCRIPT_AREA

```c
// 0xF264E6DA6193AEFB
int _GET_MATCHING_ENTITIES_IN_SCRIPT_AREA(int scriptArea, ItemSet itemset, int entityType, int flags, Any p4, const char* decorator);
```

## Parameters
* **scriptArea**:
* **itemset**:
* **entityType**:
* **flags**:
* **p4**:
* **decorator**:

## Return value

## Research
```json
{
 "rva": "0x03C0B8C0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "GET_MATCHING_ENTITIES's query machinery; with flags bit 0 arg 1 is looked up in the script-area table 0x14ab5d228 (shared with _IS_POINT_IN_SCRIPT_AREA/_CREATE_SCRIPT_AREA). Fills the itemset by type 1..3/decorator and returns the count; caller iterates it. | adjudicated (A)"
}
```
