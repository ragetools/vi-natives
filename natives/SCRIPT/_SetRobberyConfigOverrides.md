---
ns: SCRIPT
aliases: ["_SET_ROBBERY_OVERRIDES"]
confidence: rage.tools estimate low
---
## _SET_ROBBERY_CONFIG_OVERRIDES

```c
// 0xA7FDE5C56C8ECF4A
void _SET_ROBBERY_CONFIG_OVERRIDES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A310",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_ROBBERY_CONFIG_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "site by hash in robbery table DAT_14ab76980; allocates override block +0x228 (0x28 bytes, init -1.0) and stores the non-zero floats from struct +8/+0xc; airport heist passes {f_C=0.1}; float meaning unknown"
}
```
