---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_RADIO_SCRIPT_OVERRIDE_ACTIVE

```c
// 0x621221D12B11A7C3
BOOL _IS_RADIO_SCRIPT_OVERRIDE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04BF6800",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_RADIO_SCRIPT_OVERRIDE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args -> byte DAT_14ab5cdf8 (radio station table) +0x1000 (thunk 14451e3c0); sole call: if player in vehicle and this is 0, the script builds a radio-settings struct (type_C21AE..., same as 9204/0D4C); must sort after IS_RADIO_RETUNING and 0x49243ABE/0x3228AB12, before IS_SCRIPTED_CONVERSATION_CREATED"
}
```
