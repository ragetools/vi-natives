---
ns: PATH
confidence: rage.tools estimate low
---
## _SET_GPS_SETTING_OVERRIDE

```c
// 0x54F8BB06CCFEB1E8
void _SET_GPS_SETTING_OVERRIDE(int p0, int p1);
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
 "estimate": "PATH::_SET_GPS_SETTING_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (index 0/1, value) -> 143c23420: GPS manager 140936f40 struct +0x198 holds two optional overrides {set, value}; index 0 overrides profile setting +0x340 (getter 142a79280), index 1 setting +0x58 (142a792c0), else the user's settings from DAT_14aad3ce0; 0xB6FE1171701C7161 reads/clears them; which setting is unknown"
}
```
