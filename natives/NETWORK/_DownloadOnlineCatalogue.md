---
ns: NETWORK
confidence: rage.tools estimate low
---
## _DOWNLOAD_ONLINE_CATALOGUE

```c
// 0x942DD628601D9452
void _DOWNLOAD_ONLINE_CATALOGUE();
```

## Research
```json
{
 "rva": "0x04C12FE0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "NETWORK::_DOWNLOAD_ONLINE_CATALOGUE",
 "estimate_confidence": "low",
 "estimate_evidence": "no args -> 144c20300: on online data manager DAT_14aae3b68, unless slot busy, sets +0x2dcb and 143241e40(slot,0,0,3) requests a refresh; gamemodes calls it when the requested id is 0xF10E895C after NETWORK_TRY_ACCESS_TUNABLE_BOOL_HASH."
}
```
