---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_USER_SETTING_DISABLED

```c
// 0xFC1AC7DA6AC6BC36
BOOL _IS_USER_SETTING_DISABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044C0BB0",
 "calls": 6,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_USER_SETTING_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_145e53370: NOT byte +0x377 of the user settings object (DAT_14aad3ce0 vfunc +0x48), next to the +0x375..+0x384 getters; shared shortens a hint display from 6000 to 3000 ms and skips it when false, next to 0x808D's timed UI message"
}
```
