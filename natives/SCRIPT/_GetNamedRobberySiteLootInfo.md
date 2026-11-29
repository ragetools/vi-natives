---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GET_NAMED_ROBBERY_SITE_LOOT_INFO

```c
// 0xCE1480EC0FB9D9B8
BOOL _GET_NAMED_ROBBERY_SITE_LOOT_INFO(int p0, int p1, int p2, BOOL p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04469150",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_NAMED_ROBBERY_SITE_LOOT_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (site hash, key, key2, bool, out) -> bool; maps 0x14ab76b88/0x14ab76b98/0x14ab76ba8 right after the robbery site tables; out+8 int (+0x18 of record, parent chain +0x38), out+0xc/+0x10 two floats offset by a 16-byte pair, out+0x14/0x15 bytes; script takes all keys from the item database and reports \"security\" (0xC014351C) and a two-number message; same site argument as 0x46C772BF4E1"
}
```
