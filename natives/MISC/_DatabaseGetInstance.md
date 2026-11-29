---
ns: MISC
confidence: rage.tools estimate low
---
## _DATABASE_GET_INSTANCE

```c
// 0x48850716AEC19525
Any _DATABASE_GET_INSTANCE();
```

## Return value

## Research
```json
{
 "rva": "0x03CCFFC0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_DATABASE_GET_INSTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> script object: FUN_145a6fb60 allocates or returns the engine singleton of script class 0x0D17D227B48CFB96 (FUN_141ed5120 checks the thread's type map); scripts cache it in Global_A8 and call its methods with (Type, key hash) pairs (Method_55, Method_52, Method_31); noun a guess; bracket _CREATE_COMBAT_GROUP..DESTROY_CAM"
}
```
