---
ns: PED
aliases: ["_IS_ANIMAL_SKINNED"]
confidence: rage.tools estimate low
---
## _IS_BLOODY

```c
// 0xE63EAC6E775AA9B4
BOOL _IS_BLOODY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCF4C0",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_BLOODY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> FUN_14062d8c0: weighted count of ped damage decals (FUN_144ef6960 on list DAT_14aaf4228[byte], flags 0x12/0x22/0x42 excluding 8, weights DAT_14aaf40a8..b0) >= threshold DAT_14aaf40b4 (parsed tuning block); siblings 0x20FE5344A5BD5052 (flags 0x14/0x24/0x44) and 0x97604F3347D5F23A (flags 0x10010/0x10020/0x10040); scripts check all three on the player before partner or bouncer "
}
```
