---
ns: STREAMING
confidence: rage.tools exe-behaviour+list
---
## IS_SWITCH_READY_FOR_DESCENT

```c
// 0x7E8A1661E70C1641
BOOL IS_SWITCH_READY_FOR_DESCENT();
```

## Return value

## Research
```json
{
 "rva": "0x044603F0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> bool: switch active (1451ed070) and 14265c150 of the switch manager; GTA V name in order with A927 and 2DDE (READY < SKIPPING < TO_MULTI), all in the switch block after 9BBE"
}
```
