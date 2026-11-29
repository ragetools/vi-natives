---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TUNE_OVERRIDE_RADIO

```c
// 0x40AAB1CCD2216464
void _TUNE_OVERRIDE_RADIO(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFA630",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_TUNE_OVERRIDE_RADIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: bool -> 144bfb100: station 140643e00(radio+4000 index, radio+0xfa8) of the radio manager DAT_14ab5cdf8 (first level only), then 142432610(station, 8, id, bool) with id from 1419770a0(&id,8,bool) (bool: radio+0xf54, else the default listener +0x1c0); the command wave-3 _TUNE_ENTITY_RADIO (31B0) sends; between 31B0 and UNFREEZE_RADIO_STATION; its one call passes 0"
}
```
