---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_TRANSPORT_FLAG_OVERRIDES

```c
// 0x5F097CD78E049BE2
void _RESET_TRANSPORT_FLAG_OVERRIDES();
```

## Research
```json
{
 "rva": "0x04505E30",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_TRANSPORT_FLAG_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "(): zeroes the 160-bit mask global 0x149e25670 that 0x6A98 builds from a script int list; scripts call it when clearing their own override bit, followed by 0xBEF1(1,0)"
}
```
