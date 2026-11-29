---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_LOCATION_SLOT_ENTITIES

```c
// 0x42E6BD7968107E3E
void _CLEAR_LOCATION_SLOT_ENTITIES();
```

## Research
```json
{
 "rva": "0x03CCE330",
 "calls": 26,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_LOCATION_SLOT_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args: FUN_14208e070 takes the current thread id (TLS+0x1478 -> +8 -> +0x348) and FUN_1418e8a00 walks the 12-byte list DAT_1492dfad0 {thread, location hash, slot}, calling FUN_14066f280(hash, slot, 0) which nulls the entity in location table DAT_149e25070 slot (+0x50 + slot*0x40) and drops the entry; the list is filled by 0x65F45909812A5248 (FUN_141b12d20 adds when entity != 0); s"
}
```
