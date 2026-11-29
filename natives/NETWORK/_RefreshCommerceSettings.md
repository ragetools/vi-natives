---
ns: NETWORK
confidence: rage.tools estimate low
---
## _REFRESH_COMMERCE_SETTINGS

```c
// 0x9C14A58ACAFF1F22
void _REFRESH_COMMERCE_SETTINGS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C16160",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_REFRESH_COMMERCE_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> true: 1440eb500(DAT_14aad5e08) rebuilds a string into its object (+0x288) when online; false: 1440eb360 with a default; called with a tunable bool next to 0x942DD628601D9452 (estimate DOWNLOAD_COMMERCE_CATALOGUE) and before 0x5B9D (scripthook RELEASE_ALL_COMMERCE_ITEM_IMAGES); subsystem guessed"
}
```
