---
ns: PLAYER
aliases: ["_IS_IN_TRAVERSAL_STATE"]
confidence: rage.tools estimate low
---
## _IS_CUSTOM_LOCOMOTION_STATE_ACTIVE

```c
// 0x379D9C2ABBEBA368
BOOL _IS_CUSTOM_LOCOMOTION_STATE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04502B20",
 "calls": 13,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_CUSTOM_LOCOMOTION_STATE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "local player ped (DAT_14ab56e38) +0x9c id -> component int property 0xDD068F98 (via the FakeSetPedLocoInjured helper) is any of 1..10; scripts holster the weapon or read the left stick while it holds; which states 1..10 are is unknown"
}
```
