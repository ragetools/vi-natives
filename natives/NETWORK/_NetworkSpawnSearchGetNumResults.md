---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_SEARCH_GET_NUM_RESULTS

```c
// 0x8DA7CBB0391AC350
int _NETWORK_SPAWN_SEARCH_GET_NUM_RESULTS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C15CE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(search id) -> int via 143245720(list +0x40, count +0x48, id); the loop bound for 0xFCD1 in the state-3 branch"
}
```
