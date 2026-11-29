---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_METER_FRACTION

```c
// 0x0C1B0CE52D9F9DE1
float _GET_METER_FRACTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500030",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_METER_FRACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: index -> float: *(DAT_14a02d000+0x28)[index*0x90 + 0x58]; gamemodes multiplies it by 100 for a percentage when 0x56FE0B2B53CD3EE7(x) == 2; table owner unknown"
}
```
