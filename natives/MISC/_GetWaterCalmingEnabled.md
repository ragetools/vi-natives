---
ns: MISC
aliases: ["GET_USINGNIGHTVISION"]
confidence: rage.tools estimate low
---
## _GET_WATER_CALMING_ENABLED

```c
// 0x52ABE06D336CE110
BOOL _GET_WATER_CALMING_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x03C0CB90",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_WATER_CALMING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: 140313300(0xBA6F5E18) looks the hash up in list DAT_14ab76268 (1428e0010) and tests it active (1405dd210 negated); when true coastguardcargoship calls 0x2F40D851(0), the setter beside SET_PARTICLE_FX_OVERRIDE; estimate kept, hash unresolved",
 "scripthook_vi_guess": "GET_USINGNIGHTVISION",
 "scripthook_vi_confidence": "inferred-medium"
}
```
