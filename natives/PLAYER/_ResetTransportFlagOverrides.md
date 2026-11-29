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
 "estimate_evidence": "confidence:low: () -> FUN_1408906f0 zeroes the 160-bit mask DAT_149e25670 that 0x6A9862855B3B2CB4 (0x4509010, FUN_14450f8e0) builds from a script int list and FUN_140950480 ORs into an object +0x1330 flag set every update; robbergetvehicle/introprologue pair the two around a script bit; what the flags mean is unknown"
}
```
