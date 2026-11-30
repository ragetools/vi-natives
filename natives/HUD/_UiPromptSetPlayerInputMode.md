---
ns: HUD
aliases: ["_SET_PLAYER_STANCE_STATE"]
confidence: rage.tools estimate low
---
## _UI_PROMPT_SET_PLAYER_INPUT_MODE

```c
// 0xFBF3B1BC86379A34
void _UI_PROMPT_SET_PLAYER_INPUT_MODE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0450BD20",
 "calls": 43,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "HUD::_UI_PROMPT_SET_PLAYER_INPUT_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(mode 0..2, bool) -> local player ped component 0x13, 1439aa7f0(comp, mode!=0, mode==1?5:3 or 0, bool, ...) sets state +0x35bd0 and flag 0x2000; heist scripts pass (1,0)/(2,0); name only fits the prompt-setter window, noun a guess"
}
```
