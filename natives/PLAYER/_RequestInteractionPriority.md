---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_INTERACTION_PRIORITY

```c
// 0xCFA33217B89C90E4
void _REQUEST_INTERACTION_PRIORITY(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045058C0",
 "calls": 264,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(interaction handle, priority hash): FUN_1445130d0 resolves class 0xd5cbb7e8 and FUN_141cbe320 queues {id, hash, 1} on the library request list (+0x6e00) when FUN_1405049f0 finds the hash in its sorted table; literal \"PRIORITY_HIGH\" and 0x06AA2329/0x904757EF on fresh interactions; sorts REMOVE_* < REQUEST_I < REQUEST_PROP_SET"
}
```
