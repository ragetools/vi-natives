---
ns: UIEVENTS
aliases: ["_SET_MAP_POI_VISIT_TRACKING"]
confidence: rage.tools estimate low
---
## _SET_MAIN_UI_NAVIGATION_TRACKING

```c
// 0xCB698BE5499AABE9
void _SET_MAIN_UI_NAVIGATION_TRACKING(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90B20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "UIEVENTS::_SET_MAIN_UI_NAVIGATION_TRACKING",
 "estimate_confidence": "low",
 "estimate_evidence": "143e960d0 stores 0x1498f8088; on false frees the visited set 0x1498f8090 and walks the groups at 0x1498f8148 releasing each; gamemodes turns it on when a map UI opens and off when it closes"
}
```
