---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_SEARCH_IS_ACTIVE

```c
// 0x528F0329465B2DE0
BOOL _NETWORK_SPAWN_SEARCH_IS_ACTIVE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C15DF0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(search id) -> 143245810 -> 143242cc0, the same running test 0x865E makes before cancelling; scripts call it before every cancel"
}
```
