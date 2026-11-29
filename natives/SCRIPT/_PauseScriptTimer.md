---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _PAUSE_SCRIPT_TIMER

```c
// 0x22659BE4BEDD26A1
void _PAUSE_SCRIPT_TIMER(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8E7E0",
 "calls": 206,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(id): the current script thread (FUN_144f61e80 / f30) +0x428 timer list; FUN_141a4aaf0 finds the entry and stores now (FUN_145332a70 of the id's time type) at +0x28 if unset; 0x282F later adds that pause to the due times; between NUM_CRIMES_SUPPRESSED and PIN_INTERIOR_IN_MEMORY"
}
```
