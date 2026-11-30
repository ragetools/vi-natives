---
ns: SCRIPT
aliases: ["_POP_SCRIPT_SIGNAL"]
confidence: rage.tools exe-ghidra-medium
---
## _DEQUEUE_SCRIPT_SIGNAL

```c
// 0x3669B73C80DCFA53
Entity _DEQUEUE_SCRIPT_SIGNAL(Hash p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x029CC300",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "1429ce1f0 = 1429cd460 with dequeue flag: returns {int, object} of the first queued entry and removes it; scripts loop while 53DA(h,0) and read [1]->f_8; POP sorted after GET_EVENT_DATA, the handler sits before it, so Dequeue"
}
```
