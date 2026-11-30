---
ns: SCRIPT
aliases: ["_GET_SCRIPT_SIGNAL_DATA"]
confidence: rage.tools exe-ghidra-medium
---
## _PEEK_SCRIPT_SIGNAL

```c
// 0x14854FAF0156CE5F
Entity _PEEK_SCRIPT_SIGNAL(Hash p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x029CC4A0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "1429cd450 = 1429cd460 without dequeue: returns {int, object} of the first entry and leaves it; scripts read [1]->f_8 after the has-signal check; peek twin of 0x3669; Peek sorts between Invoke and Post"
}
```
