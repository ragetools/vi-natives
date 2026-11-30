---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_EXTRA_LOCATION_TAGS

```c
// 0x9BFDBBCCD9146AD2
void _CLEAR_EXTRA_LOCATION_TAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE1C0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_EXTRA_LOCATION_TAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea8e0 finds the content-location entry (manager 0x149e25070), zeroes its tag count +0x2c and refreshes it via 140314900; scripts pass location hashes such as clothesthrift_sn_16_sg11249."
}
```
