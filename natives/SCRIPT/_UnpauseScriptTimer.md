---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _UNPAUSE_SCRIPT_TIMER

```c
// 0x282F8C103DA27291
void _UNPAUSE_SCRIPT_TIMER(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E92F70",
 "calls": 106,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(id): FUN_141aac720 finds the thread timer entry, adds (now - pausedAt at +0x28) to both due times at +0x10 and clears +0x28, undoing 0x2265; scripts call one or the other on the same id; between NETWORK_SET_SCRIPT_IS_SAFE_FOR_NETWORK_GAME and UNPIN_INTERIOR"
}
```
