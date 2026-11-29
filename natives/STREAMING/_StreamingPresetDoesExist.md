---
ns: STREAMING
confidence: rage.tools estimate low
---
## _STREAMING_PRESET_DOES_EXIST

```c
// 0xECEBA71714785DB6
BOOL _STREAMING_PRESET_DOES_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C17630",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "STREAMING::_STREAMING_PRESET_DOES_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (preset hash) -> 14261d670: membership in the preset map of DAT_14875b5a0 (0x150-byte groups, 0x14-byte entries keyed by hash); scripts test 0xE5D3FEB6 \"preset_onthefly_render_characters\" before requesting it"
}
```
