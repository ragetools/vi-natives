---
ns: AUDIO
aliases: ["_IS_RADIO_SCRIPT_OVERRIDE_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_SCRIPTED_CAR_RADIO_OVERRIDE_ACTIVE

```c
// 0x621221D12B11A7C3
BOOL _IS_SCRIPTED_CAR_RADIO_OVERRIDE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04BF6800",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_SCRIPTED_CAR_RADIO_OVERRIDE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "144c06450: byte radio table 14ab5cdf8 +0x1000; sole call: player in a vehicle and this false -> script builds a radio settings struct (type_C21AE...) to apply"
}
```
