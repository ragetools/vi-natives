---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_IN_TRAVERSAL_STATE

```c
// 0x379D9C2ABBEBA368
BOOL _IS_IN_TRAVERSAL_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04502B20",
 "calls": 13,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_IN_TRAVERSAL_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: local player ped DAT_14ab56e38 -> FUN_1404f57f0 tests whether int property 0xDD068F98 of its 0x60000-class component (slot 0xC, read via FUN_140140130) is any of 1..11; scripts OR it with IS_ENTITY_IN_AIR(player) and AND its negation with !IS_PED_IN_VEHICLE; what the property is (climb/vault-like movement) is a guess; must sort between _INHIBIT_INTERACTION and _IS_INTER"
}
```
