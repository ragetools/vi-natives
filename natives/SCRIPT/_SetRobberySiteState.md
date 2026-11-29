---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SET_ROBBERY_SITE_STATE

```c
// 0x4BE4B4294A8DD724
void _SET_ROBBERY_SITE_STATE(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A470",
 "calls": 20,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "14446b230: value 0 removes, else 142e013b0 stores (site hash -> value hash) in map DAT_14ab76ba8 (robbery manager globals); robberbankjob sets its three sites 0xFDC4388A/0x73B950B1/0xC3FE9FB2 to 0xA9023A68 or 0xC608F444"
}
```
