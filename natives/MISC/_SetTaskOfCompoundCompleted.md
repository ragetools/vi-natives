---
ns: MISC
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_TASK_OF_COMPOUND_COMPLETED

```c
// 0x1D7FBA4C5BE761AA
void _SET_TASK_OF_COMPOUND_COMPLETED(Hash compound, Hash task, BOOL completed);
```

## Parameters
* **compound**:
* **task**:
* **completed**:

## Research
```json
{
 "rva": "0x03C16430",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "143c23710: the compound item's counter is set to its maximum (+0x10) or 0, posting change and completion events (completed byte toggled at max); scripts pass compound and item hashes with 1 after 0x5817(compound,item). | adjudicated (A)"
}
```
