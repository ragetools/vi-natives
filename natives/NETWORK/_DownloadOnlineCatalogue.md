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
 "estimate_evidence": "confidence:low: no args -> 144c20300: 1432424d0(DAT_14aae3b68, 3) requests a refresh of slot 3 of an online data manager (sets +0x2dcb, 143241e40); gamemodes calls it after NETWORK_TRY_ACCESS_TUNABLE_BOOL_HASH and 0x2C0B(0xF10E895C); 0x2721 reads slot 2 of the same manager; between DOES_PICKUP_OBJECT_EXIST and GET_CLOSEST_OBJECT_OF_TYPE; noun a guess"
}
```
