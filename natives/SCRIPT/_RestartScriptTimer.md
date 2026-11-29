---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _RESTART_SCRIPT_TIMER

```c
// 0x5DC1B8E8C7FA6938
void _RESTART_SCRIPT_TIMER(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8FCF0",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(timer id): FUN_143e96ff0 takes the current thread (FUN_144f61e80/f30) +0x428 timer list; FUN_143345bd0 finds the entry (FUN_141921a20), reads now for its time type (FUN_145332a70) and sets due += now - start, start = now (+0x18/+0x10), so the countdown starts again at full length; scripts call it each update on a held id; family of _REGISTER/_STOP/_PAUSE/_UNPAUSE_SCRIPT_TIMER; between RESET_WANTE"
}
```
