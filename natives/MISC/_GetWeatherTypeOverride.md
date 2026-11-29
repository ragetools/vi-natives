---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_WEATHER_TYPE_OVERRIDE

```c
// 0xA8DEA12430B4DBDA
int _GET_WEATHER_TYPE_OVERRIDE();
```

## Return value

## Research
```json
{
 "rva": "0x03E88930",
 "calls": 12,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_WEATHER_TYPE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args -> hash: 1423708f0 reads [DAT_14ab46538 + idx*0x18] with idx DAT_14ab46548, a different table from GET_PREV/NEXT_WEATHER_TYPE_HASH_NAME (DAT_14ab45eb8, stride 0x38); compared to weather hashes; GET_CURR_WEATHER_STATE at 0x3e889d0 only sorts as GET_WEATHER_TYPE_TRANSITION, the real upper bound"
}
```
