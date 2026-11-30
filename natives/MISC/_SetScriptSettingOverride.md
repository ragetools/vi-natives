---
ns: MISC
aliases: ["_SET_GPS_SETTING_OVERRIDE"]
confidence: rage.tools estimate low
---
## _SET_SCRIPT_SETTING_OVERRIDE

```c
// 0x54F8BB06CCFEB1E8
void _SET_SCRIPT_SETTING_OVERRIDE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16970",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_SCRIPT_SETTING_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "143c23420: GPS manager (140936f40) settings block gets one of two optional overrides {set=1,value} (index 0 -> +0, index 1 -> +8); native.cs wraps both indices; a mission start sets (1,3) beside SET_AUDIO_FLAG"
}
```
