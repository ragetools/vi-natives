---
ns: NETWORK
aliases: ["NETWORK_ACTIVITY_SET_CURRENT"]
confidence: rage.tools estimate low
---
## _NETWORK_ACTIVITY_SET_CURRENT

```c
// 0x7C2BA845220BDA2D
void _NETWORK_ACTIVITY_SET_CURRENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C14750",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "NETWORK::_NETWORK_ACTIVITY_SET_CURRENT",
 "estimate_confidence": "low",
 "estimate_evidence": "Hash -> same activity registry DAT_14aae3810 lookup as 0x58BE, logs when missing, body otherwise stripped; story000 passes 0x4EF9B888 at story start; official name in the window with matching cells."
}
```
