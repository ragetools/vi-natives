---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_RADIO_STATION_CALLBACK

```c
// 0x091882DE52B6EA54
int _ADD_RADIO_STATION_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF0E20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_ADD_RADIO_STATION_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Delegate)->int: FUN_144c10420 checks the delegate and registers it with the radio manager DAT_14ab5cdf8 (FUN_14245fc90), -1 on failure; set beside the entity radio callbacks 0x0EBE/0x162F/0x11D6; bracket 0x0EBE < x < 0xB483; event unknown"
}
```
