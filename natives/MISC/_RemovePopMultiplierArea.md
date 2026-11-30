---
ns: MISC
aliases: ["REMOVE_POP_MULTIPLIER_AREA"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _REMOVE_POP_MULTIPLIER_AREA

```c
// 0xB7E47CDFD0425CF1
void _REMOVE_POP_MULTIPLIER_AREA(int id);
```

## Parameters
* **id**:

## Research
```json
{
 "rva": "0x04BD46B0",
 "calls": 25,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Int id on manager 14a4b9c50 (map +0x370): drops it from the pending list +0x388 or queues it on the removal list +0x398; scripts reset the stored id to -1 after. Unused official name in the window, within one cell. | adjudicated (A)"
}
```
